#!/usr/bin/env python3
"""
Generate Google Calendar compatible .ics file from NVIDIA US holidays data.
"""

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Dict
import uuid


def escape_text(text: str) -> str:
    """Escape special characters for iCalendar format."""
    return text.replace('\\', '\\\\').replace(',', '\\,').replace(';', '\\;').replace('\n', '\\n')


def format_datetime(date_str: str) -> str:
    """Convert YYYY-MM-DD to iCalendar DATE format."""
    return date_str.replace('-', '')


def generate_ics(holidays: List[Dict], output_file: Path) -> None:
    """Generate an iCalendar (.ics) file from holidays data."""
    
    # Use a fixed timestamp for DTSTAMP to prevent unnecessary git diffs when regenerating
    now = "20251127T174831Z"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        # Write iCalendar header
        f.write('BEGIN:VCALENDAR\r\n')
        f.write('VERSION:2.0\r\n')
        f.write('PRODID:-//NVIDIA//NVIDIA US Holidays//EN\r\n')
        f.write('CALSCALE:GREGORIAN\r\n')
        f.write('METHOD:PUBLISH\r\n')
        f.write(f'X-WR-CALNAME:NVIDIA US Holidays\r\n')
        f.write(f'X-WR-CALDESC:Official NVIDIA US Holidays Calendar\r\n')
        f.write(f'X-WR-TIMEZONE:America/Los_Angeles\r\n')
        
        # Write each holiday as an event
        for holiday in holidays:
            date_str = holiday['date']
            name = escape_text(holiday['name'])
            description = escape_text(holiday.get('description', ''))
            holiday_type = holiday.get('type', 'federal')
            
            import hashlib
            
            # Generate deterministic ID for this event based on date and name
            unique_string = f"{date_str}-{name}"
            event_hash = hashlib.md5(unique_string.encode('utf-8')).hexdigest()
            event_uid = f"{event_hash}@nvidia-us-holidays"
            
            # Format date (all-day event uses DATE format, not DATE-TIME)
            ics_date = format_datetime(date_str)
            
            # Write event
            f.write('BEGIN:VEVENT\r\n')
            f.write(f'UID:{event_uid}\r\n')
            f.write(f'DTSTAMP:{now}\r\n')
            f.write(f'DTSTART;VALUE=DATE:{ics_date}\r\n')
            f.write(f'DTEND;VALUE=DATE:{ics_date}\r\n')
            f.write(f'SUMMARY:{name}\r\n')
            
            # Format description based on type
            type_label = {
                'federal': 'Federal Holiday',
                'company': 'Company Holiday',
                'freeday': 'NVIDIA Free Day'
            }.get(holiday_type, holiday_type)
            
            if description:
                # Avoid redundancy if description already matches type label
                if description.lower() == type_label.lower():
                    f.write(f'DESCRIPTION:{type_label}\r\n')
                else:
                    f.write(f'DESCRIPTION:{description} ({type_label})\r\n')
            else:
                f.write(f'DESCRIPTION:{type_label}\r\n')
            
            # Set color based on type (Google Calendar supports X-APPLE-CALENDAR-COLOR)
            if holiday_type == 'freeday':
                f.write('X-APPLE-CALENDAR-COLOR:#1A73E8\r\n')  # Blue for freedays
            elif holiday_type == 'company':
                f.write('X-APPLE-CALENDAR-COLOR:#34A853\r\n')  # Green for company holidays
            else:
                f.write('X-APPLE-CALENDAR-COLOR:#EA4335\r\n')  # Red for federal holidays
            
            f.write('TRANSP:TRANSPARENT\r\n')  # Mark as free time (all-day event)
            f.write('STATUS:CONFIRMED\r\n')
            f.write('END:VEVENT\r\n')
        
        # Write iCalendar footer
        f.write('END:VCALENDAR\r\n')
    
    print(f"✓ Generated calendar file: {output_file}")
    print(f"✓ Added {len(holidays)} holidays")


def main():
    """Main function to generate the calendar file."""
    script_dir = Path(__file__).parent
    data_file = script_dir / 'data' / 'holidays.json'
    
    # Generate directly to docs/ for GitHub Pages
    docs_dir = script_dir / 'docs'
    docs_dir.mkdir(exist_ok=True)
    output_file = docs_dir / 'nvidia-us-holidays.ics'
    
    if not data_file.exists():
        print(f"Error: Holidays data file not found at {data_file}")
        return 1
    
    # Load holidays data
    with open(data_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    holidays = data.get('holidays', [])
    if not holidays:
        print("Error: No holidays found in data file")
        return 1
    
    # Generate .ics file directly to docs/
    generate_ics(holidays, output_file)
    
    print(f"\n📅 Calendar Feed URLs:")
    print(f"   Google Calendar Feed: https://raw.githubusercontent.com/fatestudio/nvidia-us-holidays/main/docs/nvidia-us-holidays.ics")
    print(f"   WebCal: webcal://raw.githubusercontent.com/fatestudio/nvidia-us-holidays/main/docs/nvidia-us-holidays.ics")
    print(f"   Manual Download:  https://fatestudio.github.io/nvidia-us-holidays/nvidia-us-holidays.ics")
    print(f"\n📥 To subscribe in Google Calendar:")
    print(f"   1. Go to https://calendar.google.com")
    print(f"   2. Click the '+' next to 'Other calendars'")
    print(f"   3. Select 'From URL'")
    print(f"   4. Enter: https://raw.githubusercontent.com/fatestudio/nvidia-us-holidays/main/docs/nvidia-us-holidays.ics")
    print(f"   5. Click 'Add calendar'")
    print(f"\n💾 To import manually (one-time):")
    print(f"   1. Go to https://calendar.google.com")
    print(f"   2. Click the '+' next to 'Other calendars'")
    print(f"   3. Select 'Import'")
    print(f"   4. Choose the file: {output_file.name}")
    print(f"   5. Select your calendar and click 'Import'")
    
    return 0


if __name__ == '__main__':
    exit(main())

