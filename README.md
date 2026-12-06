# SauceDemo Automated Testing — CI/CD Assignment 4

**Stack:** Python, Selenium WebDriver, Pytest, pytest-html, Microsoft Edge, GitHub Actions and GitHub Pages.

This repository automates 15 independent browser tests against [SauceDemo](https://www.saucedemo.com/). Pull requests targeting `main` and pushes to `main` run the complete headless test suite on a clean Windows GitHub Actions runner. The HTML report and failure screenshots are uploaded as downloadable workflow artifacts for both passing and failing runs. Only a successful push to `main` can deploy the report to GitHub Pages.

## 1. Requirements

- Python 3.10 or newer (CI uses Python 3.11)
- Microsoft Edge installed locally
- Git
- VS Code (recommended)

Selenium Manager automatically locates/downloads a compatible Edge driver when needed.

## 2. Setup and run locally

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
python -m venv .venv
```

Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest -v
```

Generate a local HTML report:
```powershell
pytest -v --html=reports/index.html --self-contained-html
```

The browser runs headlessly. Each test gets its own fresh WebDriver session. Failed tests save screenshots in `screenshots/`. On CI, reports and screenshots are downloadable from the workflow run's **Artifacts** section.

## 3. Test plan — 15 independent cases

All tests use `standard_user` / `secret_sauce`, except TC02 and TC07. Each test starts with a fresh browser session and navigates to the required initial state.

| ID | Starting state | Inputs | Steps | Expected result |
|---|---|---|---|---|
| TC01 | Logged out, login page | `standard_user`, `secret_sauce` | Sign in | Inventory page is visible with six products |
| TC02 | Logged out, login page | `standard_user`, invalid password | Submit login | Error appears; user remains on login page |
| TC03 | Logged out | Backpack | Login, add Backpack, open cart | Cart contains Backpack with quantity 1 |
| TC04 | Logged out | Backpack | Login, add then remove Backpack, open cart | Backpack disappears; cart is empty |
| TC05 | Logged out | Backpack; omit postal code | Login, add item, checkout, leave postal code blank, continue | Validation message appears; checkout cannot advance |
| TC06 | Logged out | Valid customer details | Login, add item, enter customer details, continue, finish | Order confirmation appears |
| TC07 | Logged out | `locked_out_user`, `secret_sauce` | Submit login | Locked-account error appears; login form remains visible |
| TC08 | Logged out | Standard account | Login, open menu, log out | Login form reappears |
| TC09 | Logged out | Sauce Labs Backpack | Login, capture listing price, open product | Detail name and price match inventory listing |
| TC10 | Logged out | Sort value `lohi` | Login, sort price low-to-high | All six displayed prices are in ascending numeric order |
| TC11 | Logged out | Sort value `za` | Login, sort name Z-to-A | All six product names are in descending alphabetical order |
| TC12 | Logged out | Backpack and Bike Light | Login, add both, open cart | Badge shows 2 and both names appear |
| TC13 | Logged out | Backpack | Login, add item, open cart, Continue Shopping, reopen cart | Inventory returns and Backpack remains in cart |
| TC14 | Logged out | Backpack and Bike Light; valid details | Login, add both, checkout to overview | Subtotal equals item-price sum; total equals subtotal plus tax |
| TC15 | Logged out | Backpack | Login, add item, open cart, checkout, cancel | Cart reopens with Backpack still present |

## 4. CI/CD behavior

Workflow file: `.github/workflows/ci-cd.yml`

- **Pull request to `main`:** runs all tests; never deploys.
- **Push to `main`:** runs all tests.
- **Successful main push:** deployment job downloads the test report and publishes it to GitHub Pages.
- **Failed main push:** deployment job is skipped because it depends on the test job succeeding. The last successfully deployed report remains online.
- **Every run:** attempts to upload the HTML report and screenshots as a workflow artifact, including failed runs.

The report website includes the tested commit SHA and workflow-run link.

## 5. GitHub repository and Pages setup

1. Create a new **public** repository on GitHub. Suggested name: `saucedemo-cicd-assignment`.
2. Upload/push all project files to the repository's `main` branch.
3. Open **Settings → Pages**. Under **Build and deployment**, choose **GitHub Actions** as the source.
4. Open **Settings → Actions → General → Workflow permissions**. Ensure workflows have the permissions required by the workflow. The deployment job declares `pages: write` and `id-token: write`.
5. Push to `main` and open **Actions**. Wait for the test job and deployment job to succeed.
6. The report website will be:
   `https://YOUR-USERNAME.github.io/saucedemo-cicd-assignment/`

## 6. Required proof experiment

Do this only after a successful baseline report has been deployed.

### A. Baseline
- Push the correct tests to `main`.
- Wait for both `test` and `deploy` jobs to pass.
- Record the commit SHA, workflow run URL and Pages report URL.
- Save a screenshot showing the deployed commit ID on the report website.

### B. Deliberately fail one assertion
Temporarily change the TC01 assertion from:

```python
assert len(driver.find_elements(*page.ITEMS)) == 6
```

to:

```python
assert len(driver.find_elements(*page.ITEMS)) == 999
```

Commit and push this change to `main`. The test job must fail, the deployment job must be skipped, and the previously deployed report must still show the baseline commit ID. Download the failed run artifact and capture the failed assertion and skipped deployment from the Actions page.

### C. Restore the correct assertion
Change `999` back to `6`, commit and push to `main`, then wait for a successful test and deployment. Capture the updated commit ID on the same Pages website.

**Important:** Do not merge or push another successful main commit between the deliberate failure and the restoration, otherwise the old report may be replaced before you capture the evidence.

## 7. Submission checklist

- [ ] GitHub repository URL
- [ ] GitHub Pages report website URL
- [ ] README with setup commands and all 15 test cases
- [ ] Pull request workflow run URL
- [ ] Baseline successful main run URL and commit ID
- [ ] Deliberately failed main run URL and failed assertion evidence
- [ ] Screenshot showing deployment skipped and baseline report still online
- [ ] Restored successful main run URL and updated commit ID
- [ ] Downloadable HTML report and failure evidence

## 8. Explanation for the grader

The deliberate experiment changes TC01's expected inventory count from six products to 999, so the assertion fails because the application actually displays six products. The deployment job depends on the test job and runs only after a successful push to `main`; therefore, the failed run cannot replace the previously published report, and the baseline commit remains visible until a restored passing run is deployed.

## 9. Links to fill in after running the pipeline

- Repository: `https://github.com/YOUR-USERNAME/YOUR-REPOSITORY`
- Report website: `https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/`
- Pull request run: `PASTE_ACTIONS_RUN_URL`
- Baseline run / commit: `PASTE_RUN_URL_AND_SHA`
- Failed run: `PASTE_RUN_URL`
- Restored run / commit: `PASTE_RUN_URL_AND_SHA`

