# Testing GoHighLevel workflows with a fresh contact

Testing a workflow with a fresh contact catches things an old test
contact can hide. Old tags and filled fields can make a broken trigger
look fine, because the conditions were already true before the test ran.

A clean contact shows what a real lead would actually go through:

- No tags, no custom field values, no pipeline stage yet.
- Run the real entry point, for example submit the actual form.
- Check each step: trigger fired, tags added, messages queued, stage moved.
- Delete the test contact after, or keep one clearly named test contact
  and reset its fields before every run.
