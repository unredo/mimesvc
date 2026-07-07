import argparse

from .constants import url

repetitions_per_file = 30


def get_args(name: str) -> tuple[str, int]:
	parser = argparse.ArgumentParser(prog=name, usage="%(prog)s [options]")
	parser.add_argument("-u", help="target URL", default=url)
	parser.add_argument("-r", help="repetitions per file", default=repetitions_per_file)
	args = parser.parse_args()
	return (args.u, int(args.r))
