# Lemonade Benchmark Data

Just dumping some results from `lemonade bench`

If there's a known product name ("MinisForum MS-S1 Max") I use that,
otherwise I use something based on`pc_<cpu>_<gpu>`.

The `lemonade_textgen_benchmark.sh` script runs a bunch of tests using
4B (or smaller) models, and will download about 40GB of models. Maybe
don't run this over your metered cellular data connection...

It'll also grab `/v1/system-info`.

The `lemonade_benchmark_converter.py` script ingests a benchmark JSON
file into CSV, which could be imported into a spreadsheet.
