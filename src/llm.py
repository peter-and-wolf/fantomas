from langchain_core.language_models import BaseChatModel
from langchain_deepseek import ChatDeepSeek
from langchain_gigachat import GigaChat
from langchain_openai import ChatOpenAI
from langchain_community.chat_models import ChatYandexGPT

from config import settings


all_models = {
  'deepseek': 'deepseek-chat',
  'gigachat 2 max': 'gigachat-2-max',
  'Qwen3 235B A22B Instruct ($0.08/$0.55)': 'qwen/qwen3-235b-a22b-2507',
  'Qwen3 32B ($0.05/$0.20)': 'qwen/qwen3-32b',
  'Gemini 2.5 Flash ($0.30/$0.50)': 'google/gemini-2.5-flash',
  'Mixtral 8x7B Instruct ($0.54/$0.54)': 'mistralai/mixtral-8x7b-instruct',
  'Grok 4 Fast ($0.20/$0.50)': 'x-ai/grok-4-fast',
  'GPT-5 ($1.25/$10)': 'openai/gpt-5'
}


def get_llm(model_name: str) -> BaseChatModel:
  if model_name == 'deepseek':
    return ChatDeepSeek(
      api_key=settings.deepseek_api_key,
      model=all_models[model_name] 
    )
  elif model_name == 'gigachat 2 max':
    return GigaChat(
      credentials=str(settings.gigachat_api_key), 
      model=all_models[model_name], 
      verify_ssl_certs=False, 
    )
  elif model_name == 'yandexgpt':
    return ChatYandexGPT(
      api_key=settings.yandexgpt_api_key, 
      model_uri=all_models[model_name], 
    ) 
  else:
    return ChatOpenAI(
      base_url='https://openrouter.ai/api/v1',
      api_key=settings.openrouter_api_key, 
      model=all_models[model_name], 
    )
