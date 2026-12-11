import {readFile, writeFile} from "fs/promises";
import {basename} from "path";
import {load} from "js-yaml";
import nunjucks from "nunjucks";

// Based on: https://github.com/alphagov/govuk-frontend/blob/v6.3.0/shared/tasks/components.mjs

async function generateFixture(templateDataPath) {
    const templateData = load(await readFile(templateDataPath, "utf8"));
    const templateName = basename(templateDataPath, ".yaml");
    const templatePath = `govuk/${templateName}.njk`;
    const env = nunjucksEnv();

    const fixtures = {
        template: templateName,
        fixtures: await Promise.all(templateData.examples.map(
            async (example) => ({
                name: example.name,
                options: example.options,
                html: renderTemplate(env, templatePath, example.options.variables, example.options.blocks).trim()
            })
        ))
    };

    const fixturesJson = JSON.stringify(fixtures, null, 4) + "\n";
    await writeFile("fixtures.json", fixturesJson);

    for (const fixture of fixtures.fixtures) {
        const fixturePath = `template-${fixture.name.replaceAll(" ", "-")}.html`;
        await writeFile(fixturePath, fixture.html + "\n");
    }
}

// Based on: https://github.com/alphagov/govuk-frontend/blob/v6.3.0/shared/lib/components.js

function nunjucksEnv() {
    const frontendPath = "node_modules/govuk-frontend/dist";
    return nunjucks.configure([frontendPath], {trimBlocks: true, lstripBlocks: true});
}

function renderTemplate(env, templatePath, variables, blocks) {
    let source = `{% extends "${templatePath}" %}\n`;

    for (const [name, content] of Object.entries(variables || {})) {
        source += `{% set ${name} = "${content}" %}\n`;
    }

    for (const [name, content] of Object.entries(blocks || {})) {
        source += `{% block ${name} -%}${content}{%- endblock %}\n`;
    }

    return env.renderString(source);
}

await generateFixture("template.yaml");
