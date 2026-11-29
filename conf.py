try:
    # python 3.11
    from tomllib import loads as toml_load
except ImportError:
    from rtoml import load as toml_load

import logging
from os import environ
from os.path import exists


NO_DEFAULT = object()


class ConfigurationItemNotFound(Exception):
    pass


class InfobeamerCmsConfig:
    def __init__(self):
        with open(environ["SETTINGS"]) as f:
            self.toml_config = toml_load(f.read())

    def __getitem__(self, item):
        return self.get(item)

    def get(self, item, default=NO_DEFAULT):
        if not isinstance(item, tuple):
            item = tuple(item.split("/"))

        result = self.toml_config.copy()
        for seg in item:
            result = result.get(seg)

            if result is None:
                break

        if result is not None:
            return result

        filename = environ.get(f"INFOBEAMER_CMS__{'__'.join(item)}".upper())
        if filename and exists(filename):
            with open(filename) as f:
                return f.read().strip()

        if default != NO_DEFAULT:
            return default

        raise ConfigurationItemNotFound("/".join(item))


CONFIG = InfobeamerCmsConfig()

logging.basicConfig(
    format="[%(levelname)s %(name)s] %(message)s",
    level=logging.INFO,
)
