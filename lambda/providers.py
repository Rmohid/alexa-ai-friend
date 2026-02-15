"""Provider configurations for Alexa AI Friend."""

PROVIDERS = {
    'deepseek': {
        'name': 'DeepSeek',
        'api_endpoint': 'https://api.deepseek.com/chat/completions',
        'api_key_env': 'DEEPSEEK_API_KEY',
        'model': 'deepseek-reasoner',
        'dynamic_model': False,
        'model_filter': None,
        'fallback_model': None,
        'system_prompt': 'You are a helpful AI assistant that provides clear, concise answers suitable for voice interaction.',
        'extra_headers': {},
        'temperature': 0.7,
        'max_tokens': 150,
        'timeout': 10,
        'voice': 'Matthew',
        'launch_greeting': (
            "Hi! I'm your DeepSeek friend, ready to help you understand anything. "
            "What would you like to learn about? Just ask me any question!"
        ),
        'help_text': (
            "I'm your DeepSeek friend, an AI that loves to explain complex topics. "
            "You can ask me anything you're curious about, from science to history to technology. "
            "For example, try asking 'what is quantum computing?' or "
            "'explain how black holes work'. What would you like to learn about?"
        ),
        'followup': "Is there anything else you'd like to know?",
        'ask_reprompt': "What else would you like to learn about?",
        'goodbye': "Goodbye! I enjoyed our chat. Come back anytime you want to learn something new!",
        'error_config': "I apologize, but I need to be properly configured first. Please contact the skill administrator.",
        'error_credits': "I apologize, but I'm unable to help right now. Please try again later.",
        'error_timeout': "I'm sorry, but the request took too long. Please try asking again.",
        'error_connection': "I'm having trouble connecting right now. Please try again in a moment.",
        'error_general': "I'm having trouble thinking right now. Could you try asking me again?",
    },
    'gpt': {
        'name': 'GPT',
        'api_endpoint': 'https://openrouter.ai/api/v1/chat/completions',
        'api_key_env': 'OPENROUTER_API_KEY',
        'model': None,
        'dynamic_model': True,
        'model_filter': 'openai/',
        'fallback_model': 'openai/gpt-4-1106-preview',
        'system_prompt': None,
        'extra_headers': {'HTTP-Referer': 'http://localhost:3000'},
        'temperature': None,
        'max_tokens': None,
        'timeout': None,
        'voice': 'Ivy',
        'launch_greeting': (
            "Hello! I'm your GPT friend, delighted to assist you today. "
            "I rather enjoy thoughtful discussions on any topic you fancy. "
            "What shall we explore together?"
        ),
        'help_text': (
            "I'm your GPT friend, and I'd be delighted to engage in thoughtful discussions "
            "on any topic that interests you. Whether it's literature, science, philosophy, or "
            "current events, I'm quite well-versed in a variety of subjects. "
            "Perhaps you'd like to ask about 'the impact of artificial intelligence on society' or "
            "'the most influential books in history'? What piques your interest?"
        ),
        'followup': "Shall we explore another topic?",
        'ask_reprompt': "What else would you like to discuss?",
        'goodbye': "It's been a pleasure chatting. Do come back when you'd like another enlightening conversation!",
        'error_config': "I do apologise, but I seem to be missing my configuration. Perhaps the skill administrator could assist?",
        'error_credits': "I do apologise, but I'm unable to assist at the moment. Might we continue our chat later?",
        'error_timeout': "I do apologise, but that took rather too long. Shall we try again?",
        'error_connection': "I do apologise, but I'm having a bit of trouble connecting. Might we try again?",
        'error_general': "I do apologise, but I'm having a bit of trouble with that. Might we try again?",
    },
    'grok': {
        'name': 'Grok',
        'api_endpoint': 'https://openrouter.ai/api/v1/chat/completions',
        'api_key_env': 'OPENROUTER_API_KEY',
        'model': None,
        'dynamic_model': True,
        'model_filter': 'xai/',
        'fallback_model': 'xai/grok-1',
        'system_prompt': None,
        'extra_headers': {'HTTP-Referer': 'http://localhost:3000'},
        'temperature': None,
        'max_tokens': None,
        'timeout': None,
        'voice': 'Justin',
        'launch_greeting': (
            "Hey there! I'm your Grok friend, ready to tackle any topic with a fresh perspective. "
            "I love making complex ideas simple and fun to understand. "
            "What's on your mind?"
        ),
        'help_text': (
            "I'm your Grok friend, and I love breaking down complex ideas into simple, fun explanations. "
            "You can ask me about anything - tech, science, culture, you name it! "
            "Try something like 'explain blockchain like I'm five' or "
            "'what's the deal with quantum computers?' What interests you?"
        ),
        'followup': "Got any other interesting questions for me?",
        'ask_reprompt': "What else would you like to explore?",
        'goodbye': "See you later! Come back when you want to explore more cool ideas!",
        'error_config': "Oops, looks like I need a quick setup. Ask the skill administrator to help me out!",
        'error_credits': "I need a quick recharge! Check back with me later?",
        'error_timeout': "That one took too long! Mind trying again?",
        'error_connection': "Having a bit of trouble connecting. Try again in a sec?",
        'error_general': "My brain's a bit fuzzy right now. Mind trying that question again?",
    },
}
