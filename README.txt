A wrapper around the "fonttools" library to generate .ttf, .otf, .woff, .woff2 files from a font. Made so I don't have
to keep looking up "generate webfont offline".

Build it into an executable:
./build.sh

Use it:
webfonts [--outfile <name>] [--ttf] [--otf] [--woff] [--woff2] <input_file>

--outfile <name>       Output file name (with no extension). Uses the input file name if not specified.
--ttf                  Generate a .ttf file.
--otf                  Generate a .otf file.
--woff                 Generate a .woff file.
--woff2                Generate a .woff2 file.
<input_file>           The font file to generate the webfont from.

If no formats are specified, all formats are generated (except the input file's format).
