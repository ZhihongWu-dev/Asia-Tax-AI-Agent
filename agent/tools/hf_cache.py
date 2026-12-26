"""Whether a Hugging Face model is already on this machine (2026-12-26, defect 13).

A model in the local cache loads with local_files_only=True, so no load asks the hub; a model not yet there is downloaded
on first use (requirements.txt). The switch is per load, not HF_HUB_OFFLINE, which the hub library reads once at import
and which therefore cannot differ between two models of one process. HF_HUB_OFFLINE set by the user still forces offline.
"""


def local(repo):
    """True when repo's config.json is in the local Hugging Face cache."""
    try:
        from huggingface_hub import try_to_load_from_cache
    except ImportError:
        return False
    return isinstance(try_to_load_from_cache(repo, "config.json"), str)
