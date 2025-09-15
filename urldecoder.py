#!/usr/bin/env python
import argparse as cli
from urllib.parse import quote_plus, unquote_plus 

parser = cli.ArgumentParser(usage="./urldecoder [mode] [URL]")
parser.add_argument("mode", nargs="?", help="pass url without args to decode, pass e URL to encode")
parser.add_argument("url", help="url to parse")
args = parser.parse_args()

if args.mode == "e":
    print(quote_plus(args.url))
else:
    print(unquote_plus(args.url))

