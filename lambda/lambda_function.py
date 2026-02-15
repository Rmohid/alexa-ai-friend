#!/usr/bin/env python3
"""Alexa AI Friend -- a multi-provider Alexa skill for chatting with LLMs.

Set the LLM_PROVIDER environment variable to 'deepseek', 'gpt', or 'grok'.
"""

from ask_sdk_core.skill_builder import SkillBuilder
from ask_sdk_core.dispatch_components import AbstractRequestHandler, AbstractExceptionHandler
from ask_sdk_core.handler_input import HandlerInput
from ask_sdk_model import Response
import requests
import json
import os
import logging
import traceback
import time
from datetime import datetime, timedelta

from providers import PROVIDERS

logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Load provider config from environment
PROVIDER_NAME = os.environ.get('LLM_PROVIDER', 'deepseek')
PROVIDER = PROVIDERS[PROVIDER_NAME]

# Model cache for dynamic model providers (GPT, Grok via OpenRouter)
_model_cache = {'timestamp': None, 'model': None}


def get_model():
    """Return the model identifier. For dynamic providers, fetch and cache the latest model."""
    if not PROVIDER['dynamic_model']:
        return PROVIDER['model']

    if (_model_cache['timestamp'] and _model_cache['model'] and
            datetime.now() - _model_cache['timestamp'] < timedelta(hours=1)):
        return _model_cache['model']

    try:
        api_key = os.environ.get(PROVIDER['api_key_env'])
        if not api_key:
            raise Exception("API key not configured")

        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json',
        }
        response = requests.get('https://openrouter.ai/api/v1/models', headers=headers)
        response.raise_for_status()

        models = response.json()
        prefix = PROVIDER['model_filter']
        chat_models = [
            m for m in models
            if m['id'].startswith(prefix) and 'chat' in m.get('capabilities', [])
        ]
        if not chat_models:
            raise Exception(f"No chat models found for {prefix}")

        latest = sorted(chat_models, key=lambda x: x.get('created_at', ''), reverse=True)[0]['id']
        _model_cache['timestamp'] = datetime.now()
        _model_cache['model'] = latest
        return latest

    except Exception:
        return PROVIDER['fallback_model']


def ssml(text):
    """Wrap text in SSML voice tags for the configured provider voice."""
    return f'<speak><voice name="{PROVIDER["voice"]}">{text}</voice></speak>'


class LaunchRequestHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return handler_input.request_envelope.request.type == "LaunchRequest"

    def handle(self, handler_input):
        return (
            handler_input.response_builder
                .speak(ssml(PROVIDER['launch_greeting']))
                .ask(ssml("What would you like to know?"))
                .response
        )


class AskIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return (handler_input.request_envelope.request.type == "IntentRequest" and
                handler_input.request_envelope.request.intent.name == "AskIntent")

    def handle(self, handler_input):
        try:
            slots = handler_input.request_envelope.request.intent.slots
            prompt = slots["prompt"].value
            logger.info(f"[{PROVIDER_NAME}] Prompt: {prompt}")

            api_key = os.environ.get(PROVIDER['api_key_env'])
            if not api_key:
                logger.error(f"{PROVIDER['api_key_env']} not set")
                return (
                    handler_input.response_builder
                        .speak(ssml(PROVIDER['error_config']))
                        .response
                )

            headers = {
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json',
                **PROVIDER['extra_headers'],
            }

            messages = [{'role': 'user', 'content': prompt}]
            if PROVIDER['system_prompt']:
                messages.insert(0, {'role': 'system', 'content': PROVIDER['system_prompt']})

            data = {
                'model': get_model(),
                'messages': messages,
            }
            if PROVIDER['temperature'] is not None:
                data['temperature'] = PROVIDER['temperature']
            if PROVIDER['max_tokens'] is not None:
                data['max_tokens'] = PROVIDER['max_tokens']

            kwargs = {'headers': headers, 'json': data}
            if PROVIDER['timeout'] is not None:
                kwargs['timeout'] = PROVIDER['timeout']

            start = time.time()
            response = requests.post(PROVIDER['api_endpoint'], **kwargs)
            logger.info(f"[{PROVIDER_NAME}] API call: {time.time() - start:.2f}s, status {response.status_code}")

            if response.status_code in (402, 429):
                error_data = response.json()
                if any(k in str(error_data).lower() for k in ('credit', 'quota', 'payment', 'billing')):
                    return (
                        handler_input.response_builder
                            .speak(ssml(PROVIDER['error_credits']))
                            .response
                    )

            response.raise_for_status()
            result = response.json()
            text = result['choices'][0]['message']['content']

            return (
                handler_input.response_builder
                    .speak(ssml(f"{text} {PROVIDER['followup']}"))
                    .ask(ssml(PROVIDER['ask_reprompt']))
                    .response
            )

        except requests.exceptions.Timeout:
            logger.error(f"[{PROVIDER_NAME}] Timeout")
            return (
                handler_input.response_builder
                    .speak(ssml(PROVIDER['error_timeout']))
                    .ask(ssml("What would you like to know?"))
                    .response
            )
        except requests.exceptions.RequestException as e:
            logger.error(f"[{PROVIDER_NAME}] Request error: {e}")
            return (
                handler_input.response_builder
                    .speak(ssml(PROVIDER['error_connection']))
                    .ask(ssml("What would you like to know?"))
                    .response
            )
        except Exception as e:
            logger.error(f"[{PROVIDER_NAME}] Error: {e}\n{traceback.format_exc()}")
            return (
                handler_input.response_builder
                    .speak(ssml(PROVIDER['error_general']))
                    .ask(ssml("What would you like to know?"))
                    .response
            )


class HelpIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return (handler_input.request_envelope.request.type == "IntentRequest" and
                handler_input.request_envelope.request.intent.name == "AMAZON.HelpIntent")

    def handle(self, handler_input):
        return (
            handler_input.response_builder
                .speak(ssml(PROVIDER['help_text']))
                .ask(ssml("What would you like to know?"))
                .response
        )


class CancelAndStopIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return (handler_input.request_envelope.request.type == "IntentRequest" and
                handler_input.request_envelope.request.intent.name in
                ("AMAZON.CancelIntent", "AMAZON.StopIntent"))

    def handle(self, handler_input):
        return (
            handler_input.response_builder
                .speak(ssml(PROVIDER['goodbye']))
                .response
        )


class SessionEndedRequestHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return handler_input.request_envelope.request.type == "SessionEndedRequest"

    def handle(self, handler_input):
        logger.info(f"Session ended: {handler_input.request_envelope.request.reason}")
        return handler_input.response_builder.response


class CatchAllExceptionHandler(AbstractExceptionHandler):
    def can_handle(self, handler_input, exception):
        return True

    def handle(self, handler_input, exception):
        logger.error(f"Uncaught: {exception}\n{traceback.format_exc()}")
        return (
            handler_input.response_builder
                .speak(ssml(PROVIDER['error_general']))
                .response
        )


sb = SkillBuilder()
sb.add_request_handler(SessionEndedRequestHandler())
sb.add_request_handler(LaunchRequestHandler())
sb.add_request_handler(AskIntentHandler())
sb.add_request_handler(HelpIntentHandler())
sb.add_request_handler(CancelAndStopIntentHandler())
sb.add_exception_handler(CatchAllExceptionHandler())
lambda_handler = sb.lambda_handler()
