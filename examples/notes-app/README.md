# Notes: a sample application for TestCloudlet

A small application with all three layers:

- **Web page** (`app/static/index.html`): add, check, and delete notes.
- **REST API** (`app/app.py`, Flask): `GET/POST /api/notes`, `PATCH/DELETE /api/notes/{id}`, `GET /health`.
- **Database**: PostgreSQL 16 from the TestCloudlet catalog. TestCloudlet passes `DATABASE_URL` to the app and seeds
  two notes (`initialization` in `testcloudlet.yaml`).

## Try it

1. Start Docker and TestCloudlet (http://127.0.0.1:7600). The Windows installer runs TestCloudlet as a service; from
   source, run `testcloudlet server`.
2. Create the environment as the first person (user1):

   ```bash
   testcloudlet environment create -f examples/notes-app/testcloudlet.yaml
   ```

3. Open the URL that `testcloudlet environment endpoints notes/notes-qa` shows for `notes`.
4. Share it with a second person (user2): open the environment, **More → Share**, choose the person and a level
   (level 4 gives live access; **Let them operate it** also allows start, stop, and restart). The REST API does the
   same with `POST /api/v1/environments/{id}/share` and `{"email": "...", "level": 4, "operate": true}`.
5. Sign in as user2: the environment appears under **Sharing** and on its own page.

Local demo accounts and CLI profiles, when created, go in `.env.*` files in this folder; Git ignores them.
