# GitHub setup

The repository name is `KF8EJM-USB-Key`; the USB device's displayed name is
`KF8EJM USB Key`. It is a small standalone repo containing the custom keyboard
and a build workflow. No fork of all QMK source is needed.

## Create the GitHub repository (owner)

1. Sign in to GitHub and visit https://github.com/new.
2. Choose your account (`gnl221`) as owner.
3. Repository name: `KF8EJM-USB-Key`.
4. Description: "QMK USB HID adapter for a CW paddle and auxiliary key."
5. Choose Public or Private. If uploading this entire project, leave
   initialization options (README, .gitignore, license) unchecked, as these
   are already in the project.
6. Create the repository.
7. If using the GitHub connector to upload the source, give the ChatGPT
   GitHub integration access to the new repository and provide the URL.

An existing repo with a README is also fine: use a normal clone, copy these
project files in, and commit on top of its history instead of force-pushing.

## Optional manual upload (if the connector cannot write)

From the extracted project directory, if the newly created repo is empty
and you have authenticated Git on your own computer:

```bash
git init -b main
git add .
git commit -m "Initial KF8EJM USB Key firmware and documentation"
git remote add origin https://github.com/gnl221/KF8EJM-USB-Key.git
git push -u origin main
```

If you use the GitHub CLI, authenticate with `gh auth login` as needed.
Do not put any access token into tracked files or share it in chat.

## Builds

The workflow at `.github/workflows/build.yml` runs automatically on pushes to
main/master and pull requests. If GitHub Actions is disabled for the repo,
enable it under Settings → Actions. If the integration cannot write workflow
files, the owner can upload the supplied workflow using authenticated Git or
GitHub's web editor.

A manual workflow dispatch is available under Actions → Build QMK firmware →
Run workflow once the workflow is on the default branch. Wait for the result,
inspect any failure log, then download the firmware artifact from a passing
run. It should contain one HEX for each profile: default, VIA and brackets.

## Future changes

Edit the files here, not the temporary copy installed inside QMK. Commit and
push changes to trigger a new firmware build. Consider tagging the first
hardware-tested version `v0.1.0` and attaching verified HEX binaries (and a
link to corresponding source) to the GitHub release. Do not mark the initial
alpha as production-tested until the test plan is complete.
