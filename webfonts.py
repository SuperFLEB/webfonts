import argparse
import os
from fontTools.ttLib import TTFont

parser = argparse.ArgumentParser()
parser.add_argument('--out', '-o', type=str, help='Output file name (without extension)')
parser.add_argument('--ttf', action='store_true', help='Generate TTF format')
parser.add_argument('--otf', action='store_true', help='Generate OTF format')
parser.add_argument('--woff', action='store_true', help='Generate WOFF format')
parser.add_argument('--woff2', action='store_true', help='Generate WOFF2 format')
parser.add_argument('infile', type=str, help='Input file path')

args = parser.parse_args()

infile = args.infile
infile_extension = infile.split('.')[-1].lower()
infile_name = os.path.basename(infile)
outfile = args.out if args.out else infile_name.split('.', 1)[0]

if not os.access(infile, os.R_OK):
    raise FileNotFoundError(f"Input file '{infile}' does not exist or is not readable.")

if not (args.ttf or args.otf or args.woff or args.woff2):
    args.ttf = (infile_extension != 'ttf')
    args.otf = (infile_extension != 'otf')
    args.woff = (infile_extension != 'woff')
    args.woff2 = (infile_extension != 'woff2')

font = TTFont(infile)

for format in ['ttf', 'otf']:
    if args.__dict__[format]:
        print(f"Generating {outfile}.{format}...")
        font.save(f"{outfile}.{format}")

for format in ['woff', 'woff2']:
    if args.__dict__[format]:
        print(f"Generating {outfile}.{format}...")
        font.flavor = format
        font.save(f"{outfile}.{format}")
