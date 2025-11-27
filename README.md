# NVIDIA US Holidays

A Google Calendar compatible calendar file (.ics) generator for NVIDIA US holidays and freedays according to the [official NVIDIA benefits page](https://www.nvidia.com/en-us/benefits/time-off).

## Overview

This repository contains official NVIDIA US holidays and freedays data according to the [NVIDIA benefits page](https://www.nvidia.com/en-us/benefits/time-off). It includes a script to generate a Google Calendar compatible `.ics` file that you can import into your calendar.

The calendar includes:
- **Federal Holidays**: Standard US federal holidays
- **Company Holidays**: NVIDIA-specific holidays (e.g., Day after Thanksgiving)
- **Free Days**: NVIDIA free days (additional company-provided days off)

## Quick Start

1. Generate the calendar file:
   ```bash
   python3 generate_calendar.py
   ```

2. Import into Google Calendar:
   - Go to [Google Calendar](https://calendar.google.com)
   - Click the `+` next to "Other calendars" in the left sidebar
   - Select "Import"
   - Choose the generated `nvidia-us-holidays.ics` file
   - Select your calendar and click "Import"

## Usage

### Generate Calendar File

```bash
python3 generate_calendar.py
```

This will create `nvidia-us-holidays.ics` in the repository root directory.

### Import to Other Calendars

The generated `.ics` file is compatible with:
- Google Calendar
- Apple Calendar (iCal)
- Microsoft Outlook
- Any calendar application that supports iCalendar format

### Import to Apple Calendar

1. Double-click the `nvidia-us-holidays.ics` file
2. It will automatically open in Calendar.app and add the events

### Import to Microsoft Outlook

1. Open Outlook
2. Go to File → Open & Export → Import/Export
3. Select "Import an iCalendar (.ics) or vCalendar file"
4. Choose the `nvidia-us-holidays.ics` file

## Data Format

Holidays and freedays are stored in `data/holidays.json` with the following structure:

```json
{
  "holidays": [
    {
      "name": "New Year's Day",
      "date": "2024-01-01",
      "type": "federal",
      "description": "New Year's Day"
    },
    {
      "name": "Free Day",
      "date": "2025-12-26",
      "type": "freeday",
      "description": "NVIDIA Free Day"
    }
  ]
}
```

**Types:**
- `federal`: US Federal holidays
- `company`: NVIDIA company holidays
- `freeday`: NVIDIA free days (additional company-provided days off)

## Adding or Updating Holidays

To add or update holidays and freedays:

1. Edit `data/holidays.json`
2. Add holiday entries with:
   - `name`: Holiday name
   - `date`: Date in YYYY-MM-DD format
   - `type`: "federal", "company", or "freeday"
   - `description`: Optional description
3. Run `python3 generate_calendar.py` to regenerate the .ics file
4. Re-import the calendar file into your calendar application

**Note:** This calendar is based on the official [NVIDIA benefits page](https://www.nvidia.com/en-us/benefits/time-off). For the most up-to-date information, please refer to that page.

## Requirements

- Python 3.7 or higher (uses only standard library)

## License

Licensed under the Apache License, Version 2.0. See LICENSE file for details.
