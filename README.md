# NVIDIA US Holidays

A Google Calendar compatible calendar file (.ics) generator for NVIDIA US holidays and freedays according to the [official NVIDIA benefits page](https://www.nvidia.com/en-us/benefits/time-off).

## Overview

This repository contains official NVIDIA US holidays and freedays data according to the [NVIDIA benefits page](https://www.nvidia.com/en-us/benefits/time-off). It includes a script to generate a Google Calendar compatible `.ics` file that you can import into your calendar.

The calendar includes:
- **Federal Holidays**: Standard US federal holidays
- **Company Holidays**: NVIDIA-specific holidays (e.g., Day after Thanksgiving)
- **Free Days**: NVIDIA free days (additional company-provided days off)

## Quick Start

### Subscribe to Calendar Feed (Recommended)

**Subscribe for automatic updates:**
1. Go to [Google Calendar](https://calendar.google.com)
2. Click the `+` next to "Other calendars"
3. Select "From URL"
4. Enter: `https://raw.githubusercontent.com/fatestudio/nvidia-us-holidays/main/docs/nvidia-us-holidays.ics`
5. Click "Add calendar"

The calendar will automatically update when holidays are added or modified.

**Calendar Feed URLs:**
- **WebCal:** `webcal://fatestudio.github.io/nvidia-us-holidays/nvidia-us-holidays.ics`
- **HTTPS:** `https://fatestudio.github.io/nvidia-us-holidays/nvidia-us-holidays.ics`
- **GitHub Raw:** `https://raw.githubusercontent.com/fatestudio/nvidia-us-holidays/refs/heads/main/nvidia-us-holidays.ics`

### Generate Calendar File Locally

1. Generate the calendar file:
   ```bash
   python3 generate_calendar.py
   ```

   This creates `docs/nvidia-us-holidays.ics` (used for both the calendar feed and manual import).

2. Import manually (one-time import):
   - Download from: `https://raw.githubusercontent.com/fatestudio/nvidia-us-holidays/refs/heads/main/docs/nvidia-us-holidays.ics`
   - Or use the file in `docs/nvidia-us-holidays.ics` after running the script
   - Go to [Google Calendar](https://calendar.google.com)
   - Click the `+` next to "Other calendars"
   - Select "Import"
   - Choose the downloaded `nvidia-us-holidays.ics` file
   - Select your calendar and click "Import"

## Usage

### Calendar Feed (Automatic Updates)

Subscribe to the calendar feed for automatic updates:

**Google Calendar:**
- Use: `https://raw.githubusercontent.com/fatestudio/nvidia-us-holidays/main/docs/nvidia-us-holidays.ics`
- Go to Google Calendar → "+" → "From URL" → Paste the URL

**Apple Calendar:**
- Use: `webcal://raw.githubusercontent.com/fatestudio/nvidia-us-holidays/main/docs/nvidia-us-holidays.ics`
- Or: Calendar app → File → New Calendar Subscription

**Microsoft Outlook:**
- Use: `https://raw.githubusercontent.com/fatestudio/nvidia-us-holidays/main/docs/nvidia-us-holidays.ics`
- File → Account Settings → Internet Calendars → Add

### Generate Calendar File Locally

```bash
python3 generate_calendar.py
```

This will:
- Create `docs/nvidia-us-holidays.ics` (used for both calendar feed and manual download)
- Display subscription URLs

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

## GitHub Pages Setup

To enable the calendar feed, you need to enable GitHub Pages:

1. Go to your repository settings on GitHub
2. Navigate to "Pages" in the left sidebar
3. Under "Source", select "Deploy from a branch"
4. Choose "main" branch and "/docs" folder
5. Click "Save"

Once enabled, the calendar feed will be available at:
- `https://fatestudio.github.io/nvidia-us-holidays/nvidia-us-holidays.ics`

The `generate_calendar.py` script generates the `.ics` file directly in the `docs/` directory for GitHub Pages.

## Requirements

- Python 3.7 or higher (uses only standard library)

## License

Licensed under the Apache License, Version 2.0. See LICENSE file for details.
