# GOV.UK Frontend Page template test fixtures

Interim [test fixtures](https://frontend.design-system.service.gov.uk/testing-your-html/) for the GOV.UK Frontend
[Page template](https://design-system.service.gov.uk/styles/page-template/).

See [govuk-frontend#7717](https://github.com/alphagov/govuk-frontend/issues/7717) for the upstream issue.

## Page template fixtures

Test fixtures for the page template are defined as examples in [template.yaml](./template.yaml). These examples are
rendered and written to [fixtures.json](./fixtures.json). The expected HTML for each test fixture is also written out to
`template-*.html`, for example [template-default.html](./template-default.html).

## Generating the fixtures

1. Install the packages:

   ```bash
   npm install
   ```
   
1. Generate the fixtures:

   ```bash
   npm run build
   ```
