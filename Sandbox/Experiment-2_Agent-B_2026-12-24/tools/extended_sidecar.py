"""Prints the lpc sidecar with the proposed additions, for a scratch checkout. usage: extended_sidecar.py > <file>"""
import sys

import yaml

import common

yaml.safe_dump(common.with_additions(common.routing.load_sidecar(common.SIDECAR), common.additions()), sys.stdout, sort_keys=False, allow_unicode=True)
