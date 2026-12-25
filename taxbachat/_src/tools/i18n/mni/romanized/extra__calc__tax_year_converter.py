
# "Copy result": a row as "label: value", where the value is a year span or a note (TB.msg would translate the label only)
P[:0] = [(r"^(Date or year|Year|Financial year \(previous year\)|Assessment year|Law): (.+)$", "$1: $2")]
