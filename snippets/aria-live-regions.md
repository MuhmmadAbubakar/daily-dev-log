# Aria live regions, notes from form work

- aria-live="polite" announces updates without interrupting the user. Good for form status messages.
- aria-live="assertive" interrupts. Reserve it for errors that need immediate attention.
- The live region should exist in the DOM before its text changes, or some screen readers miss it.
- Pair aria-describedby with the field it describes, and keep error text short and specific.
