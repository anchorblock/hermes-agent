"""Omnizen provider profile."""

from providers import register_provider
from providers.base import ProviderProfile

omnizen = ProviderProfile(
    name="omnizen",
    aliases=("omni",),
    env_vars=("OMNIZEN_API_KEY",),
    display_name="Omnizen",
    description="Omnizen — one key, every frontier model. Free credits to start.",
    signup_url="https://omnizen.ai",
    base_url="https://api.omnizen.ai/v1",
    default_aux_model="kimi-k2",
    fallback_models=(
        "kimi-k2.6",
        "kimi-k2",
        "deepseek-v4-flash",
    ),
)

register_provider(omnizen)
