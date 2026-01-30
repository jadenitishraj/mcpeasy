# Publishing MCPEasy to PyPI

## Prerequisites

1. **Create PyPI Account**
   - Go to https://pypi.org/account/register/
   - Verify your email

2. **Create API Token**
   - Go to https://pypi.org/manage/account/token/
   - Create a new API token
   - Save it securely (you won't see it again!)

3. **Install Build Tools**
   ```bash
   pip install build twine
   ```

## Publishing Steps

### Method 1: Manual Publishing

1. **Update version** in `pyproject.toml`:
   ```toml
   version = "0.1.0"  # Increment this
   ```

2. **Update your name and email** in `pyproject.toml`:
   ```toml
   authors = [
       {name = "Your Name", email = "your.email@example.com"}
   ]
   ```

3. **Build the package:**
   ```bash
   python -m build
   ```
   
   This creates:
   - `dist/mcpeasy-0.1.0-py3-none-any.whl`
   - `dist/mcpeasy-0.1.0.tar.gz`

4. **Check the build:**
   ```bash
   twine check dist/*
   ```

5. **Upload to PyPI:**
   ```bash
   python -m twine upload dist/*
   ```
   
   When prompted:
   - Username: `__token__`
   - Password: (paste your API token)

6. **Verify it worked:**
   ```bash
   pip install mcpeasy
   ```

### Method 2: GitHub Actions (Automatic)

1. **Add PyPI token to GitHub Secrets:**
   - Go to your repo → Settings → Secrets and variables → Actions
   - Create new secret: `PYPI_API_TOKEN`
   - Paste your PyPI API token

2. **Create a GitHub Release:**
   - Go to Releases → Create new release
   - Tag version: `v0.1.0`
   - Title: `Release 0.1.0`
   - Description: What's new
   - Publish release

3. **GitHub Actions will automatically:**
   - Build the package
   - Run tests
   - Publish to PyPI

## Testing Before Publishing

### Use TestPyPI First

1. **Create TestPyPI account:** https://test.pypi.org/

2. **Upload to TestPyPI:**
   ```bash
   python -m twine upload --repository testpypi dist/*
   ```

3. **Install from TestPyPI:**
   ```bash
   pip install --index-url https://test.pypi.org/simple/ mcpeasy
   ```

4. **Test it works!**

## Version Numbering

Follow semantic versioning (semver):

- `0.1.0` - Initial release
- `0.1.1` - Bug fixes
- `0.2.0` - New features (backward compatible)
- `1.0.0` - Stable release
- `2.0.0` - Breaking changes

## Checklist Before Publishing

- [ ] All tests pass
- [ ] Code is formatted (`black mcpeasy/`)
- [ ] No linting errors (`ruff check mcpeasy/`)
- [ ] Version number updated
- [ ] README is up to date
- [ ] Examples work
- [ ] CHANGELOG updated (if you have one)
- [ ] Your name/email in `pyproject.toml`
- [ ] LICENSE file correct

## After Publishing

1. **Update README badges:**
   - PyPI version badge will work automatically
   - Add downloads badge if desired

2. **Announce it!**
   - Post on Reddit (r/Python)
   - Tweet about it
   - Share on LinkedIn
   - Post in Discord/Slack communities

3. **Monitor:**
   - Watch for issues
   - Respond to questions
   - Review pull requests

## Troubleshooting

### "Package already exists"
- You can't re-upload the same version
- Increment version number and rebuild

### "Invalid authentication"
- Check your API token
- Make sure username is `__token__`

### "Package name taken"
- Choose a different name
- Update `name` in `pyproject.toml`

## Resources

- PyPI Docs: https://packaging.python.org/
- Twine Docs: https://twine.readthedocs.io/
- Semantic Versioning: https://semver.org/

Good luck! 🚀
