# Business Reporting Assistant

A reporting assistant that will not explain a number you have not marked as verified.

Turn figures you have marked as verified into a short management report.

## Features

- Every figure needs verified true.
- Each line is the name, the value, and the unit.
- An unverified figure rejects the whole report.
- The note says the caller marked the figures verified.

## Quick start

```bash
python business_reporting_assistant.py
python test_business_reporting_assistant.py
```

## Example

```python
from business_reporting_assistant import report
print(report([{'name':'Bookings','value':12,'unit':'orders','verified':True}])['lines'][0])
```

## How it fits together

The report does not compute a new metric. It states the figures you passed so a manager can read them, and it refuses if any row is not verified.

## Limits

This does not query a warehouse. Mark a figure verified only after it has come from the system of record.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
