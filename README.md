# Open House Packet

Give real-estate marketing teams a single review record for event timing, access, registration and approved public details.

## Run

Use Python 3.10 or later. Projects that use named time zones require the system IANA time-zone database or the optional Python tzdata package. From this project directory, run:

```sh
python3 scripts/run.py example.json
python3 check.py
```

Copy `example.json` and replace its values with your own. The tool prints JSON to standard output. Malformed input exits with status 2 and a message on standard error. All provided examples are synthetic.

## Input and output

Provide `title`, `address`, `timezone`, `starts`, `ends`, and a `facts` object. Times use ISO 8601 with a numeric offset and must agree with the named IANA zone. Facts are records with `value` and `approved`; supported keys are registration, parking, accessibility, access_instructions and contact. Only approved, nonempty facts appear in the public brief. Missing and pending approvals stay in the review checklist.

## Use in Claude

Upload the individual skill ZIP in Claude under Customize → Skills. Enable the skill and ask it to perform the workflow described in SKILL.md. Running the bundled script requires a Claude environment with code execution.

Original implementation for Kinshu.ai. Runtime uses the Python standard library. The data and files stay local when the command is run locally.
