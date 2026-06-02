# from .node_configs import NODE_CONFIGS
# from .link_configs import LINK_CONFIGS

from .node_configs_advance import NODE_CONFIGS
from .link_configs_advance import LINK_CONFIGS
# Version info
__version__ = "1.0.0"

# Convenience function
def get_all_configs():
    return {"nodes": NODE_CONFIGS, "links": LINK_CONFIGS}