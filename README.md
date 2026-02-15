# Alexa AI Friend

An Alexa skill that lets you have conversations with different AI models. Ask questions on any topic and get responses in a distinct voice and personality per provider.

## Supported Providers

| Provider | Model | Voice | Personality |
|----------|-------|-------|-------------|
| DeepSeek | deepseek-reasoner | Matthew (American male) | Educational, clear explanations |
| GPT | Latest OpenAI model (auto-detected) | Ivy (British female) | Sophisticated, nuanced analysis |
| Grok | Latest xAI model (auto-detected) | Justin (American male) | Casual, fun simplifications |

## Usage

```
"Alexa, ask ai friend what is quantum computing"
"Alexa, ask ai friend to explain black holes"
"Alexa, ask ai friend about artificial intelligence"
```

## Architecture

```
User -> Alexa -> Lambda -> Provider API (DeepSeek / OpenRouter)
                   |
            LLM_PROVIDER env var selects provider config
```

A single Lambda function serves all three providers. The `LLM_PROVIDER` environment variable (`deepseek`, `gpt`, or `grok`) selects the API endpoint, model, voice, and personality.

## Setup

1. Create an Alexa-hosted skill or deploy the Lambda manually.
2. Set environment variables on the Lambda:
   - `LLM_PROVIDER` -- one of `deepseek`, `gpt`, `grok`
   - `DEEPSEEK_API_KEY` -- required when provider is `deepseek`
   - `OPENROUTER_API_KEY` -- required when provider is `gpt` or `grok`
3. Deploy `lambda/` as the Lambda code and `skill-package/` as the Alexa skill package.

## Project Structure

```
lambda/
  lambda_function.py   # Alexa handler (provider-agnostic)
  providers.py         # Provider configurations (endpoints, voices, prompts)
  requirements.txt
skill-package/
  interactionModels/
    custom/
      en-US.json       # Alexa interaction model
```

## License

MIT
