"""Load a Hugging Face model from this machine when it is here, from the hub when it is not (2026-12-28; before: defect 13).

A cached model is loaded from its folder, which sends no request; loading it by name asks the hub even with
local_files_only=True (huggingface_hub 1.33). A model not cached, or cached in part, is downloaded on first use
(requirements.txt). HF_HUB_OFFLINE=1 set by the user still forbids the download. The collector kit ships this file with
doc_parse.py (database/tools/upload.py LEAD_EXTRA).
"""
from pathlib import Path


def load(make, repo, **kw):
    """make(repo, **kw), where make is a from_pretrained or a model class taking a name or a folder."""
    from huggingface_hub import try_to_load_from_cache
    config = try_to_load_from_cache(repo, "config.json")
    if isinstance(config, str):
        try:
            return make(str(Path(config).parent), **kw)
        except OSError:                                          # a file is missing: an interrupted download
            pass
    return make(repo, **kw)
