# Supported behavior

lookup_many takes a list of row dictionaries and a list of string keys. Every row has a string key field.

Return one entry per requested key in the requested order. A match is the first row with that key; later duplicate rows must not replace it. Missing keys return None. Repeated requested keys repeat the same selected row. Return the original row object, not a copy. Do not mutate either input.

Every call uses the current row contents. Callers may edit rows or change their order between calls. Empty rows or keys are valid.

The benchmark measures each whole lookup_many call on its declared workload. Any new index construction belongs inside that measurement. Do not replace the workload, precompute answers outside the function, cache across calls without preserving this contract, or exclude failures.
