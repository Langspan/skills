# Ticket labels

I maintain the label table in `labels.py` and review changes to its public function, `display_label(priority)`. It returns the display text for a priority code and leaves unrecognized codes as supplied. Codes are case-sensitive.

To add a priority, add its code and label to the table and its expected display text to `test_labels.py`. From this directory, run `python3 -B -m unittest -v test_labels` before local review. Python 3 is the only dependency.
