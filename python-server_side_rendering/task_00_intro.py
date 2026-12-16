#!/usr/bin/python3
"""Generate personalized invitation files from a simple template."""

import re


def generate_invitations(template, attendees):
    """Write a numbered invitation for each attendee in the current folder."""
    if not isinstance(template, str):
        print("Invalid input: template must be a string.")
        return
    if not isinstance(attendees, list) or not all(
        isinstance(attendee, dict) for attendee in attendees
    ):
        print("Invalid input: attendees must be a list of dictionaries.")
        return
    if not template:
        print("Template is empty, no output files generated.")
        return
    if not attendees:
        print("No data provided, no output files generated.")
        return

    placeholders = r"\{(name|event_title|event_date|event_location)\}"
    for index, attendee in enumerate(attendees, 1):
        def substitute(match):
            value = attendee.get(match.group(1))
            return "N/A" if value is None else str(value)

        invitation = re.sub(placeholders, substitute, template)
        filename = "output_{}.txt".format(index)
        try:
            with open(filename, "x", encoding="utf-8") as output:
                output.write(invitation)
        except FileExistsError:
            print("File already exists, not overwritten: {}".format(filename))
        except OSError as error:
            print("Could not write {}: {}".format(filename, error))
