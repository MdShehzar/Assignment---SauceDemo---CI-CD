# SauceDemo Automated Testing — CI/CD Assignment 4

**Technology Stack:** Python, Selenium WebDriver, Pytest, pytest-html, Microsoft Edge, GitHub Actions and GitHub Pages.

This project automates 15 independent browser tests against [SauceDemo](https://www.saucedemo.com/). GitHub Actions runs the tests on pull requests targeting `main` and pushes to `main`. HTML reports and failure screenshots are uploaded as workflow artifacts. Only a successful push to `main` can deploy a report to GitHub Pages.

## 1. Project Links

- **GitHub Repository:** https://github.com/MdShehzar/Assignment---SauceDemo---CI-CD
- **Live HTML Report:** https://mdshehzar.github.io/Assignment---SauceDemo---CI-CD/

## 2. Requirements

- Python 3.10 or newer
- Microsoft Edge browser
- Git
- VS Code (recommended)

Selenium Manager handles Edge WebDriver management.

## 3. Setup and Run Locally

Clone the repository:

```bash
git clone https://github.com/MdShehzar/Assignment---SauceDemo---CI-CD.git
cd Assignment---SauceDemo---CI-CD
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run all 15 tests:

```powershell
python -m pytest -v
```

Generate a local HTML report:

```powershell
python -m pytest -v --html=reports/index.html --self-contained-html
```

Failed tests also generate screenshots in the `screenshots/` directory.

## 4. Test Plan — 15 Test Cases

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC01 | Valid login | Inventory page displays six products |
| TC02 | Invalid password | Login error appears |
| TC03 | Add product to cart | Backpack appears with quantity 1 |
| TC04 | Add and remove product | Cart becomes empty |
| TC05 | Missing checkout postal code | Validation error prevents progress |
| TC06 | Complete checkout | Order confirmation appears |
| TC07 | Locked-out user login | Locked-account error appears |
| TC08 | Login and logout | Login form reappears |
| TC09 | Product details verification | Product name and price match inventory |
| TC10 | Sort products by price low-to-high | Prices appear in ascending order |
| TC11 | Sort products by name Z-to-A | Names appear in descending order |
| TC12 | Add two products | Cart badge shows 2 and both products appear |
| TC13 | Continue shopping | Previously added product remains in cart |
| TC14 | Two-item checkout calculation | Subtotal and total calculations are correct |
| TC15 | Cancel checkout | User returns to cart with product preserved |

## 5. CI/CD Pipeline

Workflow file: `.github/workflows/ci-cd.yml`

- **Pull request to main:** Runs all 15 Selenium tests. It does not deploy.
- **Push to main:** Runs all 15 Selenium tests.
- **Successful main push:** Deploys the HTML report to GitHub Pages.
- **Failed main push:** Skips deployment, preserving the previous successful report.
- **Every run:** Attempts to upload the HTML report and screenshots as artifacts, including failed runs.

The deployed report displays the tested commit ID and workflow run link.

## 6. CI/CD Proof Experiment

The project was tested using three main-branch runs.

### A. Baseline successful run

- Workflow run: https://github.com/MdShehzar/Assignment---SauceDemo---CI-CD/actions/runs/47702667986
- Commit: `45fda520a1e45205b5c2b4e08c36d1d5e2d1aaa2`
- Result: 15 tests passed and report deployment succeeded.

### B. Intentional failure run

- Workflow run: https://github.com/MdShehzar/Assignment---SauceDemo---CI-CD/actions/runs/47706156432
- Commit: `b76481e`
- Result: TC01 failed intentionally because the expected product count was changed from 6 to 5.
- The test report was uploaded as a workflow artifact.

### C. Restored successful run

- Workflow run: https://github.com/MdShehzar/Assignment---SauceDemo---CI-CD/actions/runs/47709270013
- Commit: `b77d3458f99a480fa3470a3714244552e71fb430`
- Result: Tests passed and GitHub Pages deployment succeeded.

## 7. Pull Request Workflow Run

- **Pull Request:** https://github.com/MdShehzar/Assignment---SauceDemo---CI-CD/pull/1
- **Pull-request workflow run:** https://github.com/MdShehzar/Assignment---SauceDemo---CI-CD/actions/runs/47710992087
- **Result:** Successful — all 15 Selenium tests passed.
- **Deployment:** Skipped, as expected, because this was a pull-request run rather than a successful push to `main`.

## 8. Explanation for the Grader

During the failure experiment, the TC01 assertion was temporarily changed to expect five inventory products, but SauceDemo correctly displayed six, causing the test to fail. The deployment job depends on the test job succeeding, so the failed run cannot replace the previously deployed report; after restoring the assertion and fixing the cart test's stale-element issue, the final pipeline passed and deployed the updated report.

## 9. Final Submission Checklist

- [x] GitHub repository URL
- [x] Live GitHub Pages report URL
- [x] Setup and run commands
- [x] Complete 15-case test plan
- [x] Baseline successful main-run link
- [x] Intentional failed main-run link
- [x] Restored successful main-run link
- [x] Pull-request workflow run link
- [x] Verify failed run's deployment job was skipped