# Cypheron - Python scripts

These are small helper scripts for the TryHackMe Cypheron room. They use simple Python and mostly built-in modules.

Use them only in the TryHackMe lab or another environment where you have permission to test.

## Files

- `probe.py` sends a local `.pt` file to the Task 1 upload endpoint. It is a simple replacement for the upload part of the original `probe.py`; the original file and its exact payload code were not included in the chat, so this is not an exact copy of that original script.
- `inspect_pt.py` lists the files inside a local PyTorch archive.
- `inspect_form.py` prints the form fields from the Nightmare upload page.
- `read_file.py` tests the file-path behavior in the Nightmare form.
- `download_database.py` saves the n8n SQLite database returned by the form.
- `inspect_database.py` prints user IDs/emails and workflow names/IDs from the downloaded database. It does not print password hashes.
- `forge_jwt.py` rebuilds the JWT helper using the n8n session hash format observed in the lab. It asks for the lab values instead of saving them in the script.
- `check_auth.py` checks whether the token in `n8n.jwt` can access the workflow REST endpoint.
- `inspect_setup.py` changes the lab workflow command to read `/setup.sh`, then calls the webhook.
- `open_shell.py` updates the lab workflow command with the callback IP you enter. Start your listener and trigger the webhook separately.
- `restore_workflow.py` changes the Execute Command node back to `id` after testing.

## Run

Use Python 3. No external Python packages are needed.

Run a script like this:

```bash
python3 inspect_form.py
```

The scripts ask for the target IP. They use the room addresses as defaults, but these can change when the room is restarted.

For scripts that use the authenticated n8n REST API, keep `n8n.jwt` in the same folder. Generate it with `forge_jwt.py` first.

## Important

Do not upload `n8n.jwt`, `database.sqlite`, real `.pt` payload files, screenshots containing secrets, or other challenge credentials. The `.gitignore` file in this folder excludes common local files.

The original Task 1 `probe.py` and original JWT helper source were not fully present in the conversation. The scripts here are simplified reconstructions based on the commands and results that were shared. Check them against your own notes before publishing.
