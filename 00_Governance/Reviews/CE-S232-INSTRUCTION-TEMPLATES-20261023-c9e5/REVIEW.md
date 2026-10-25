# Clarity Engine | Review the client instruction templates

These two files turn your agreed coverage into actual wording:

1. [Overall instructions](../../../05_Instruction_Generators/Review/CE-S232-TEMPLATES-20261023-c9e5/OVERALL_INSTRUCTIONS_v0.1_Review.txt): how the assistant should respond and work.
2. [Project instructions](../../../05_Instruction_Generators/Review/CE-S232-TEMPLATES-20261023-c9e5/PROJECT_INSTRUCTIONS_v0.1_Review.txt): the business, task, people, sources and limits for one project.

Check that they say what you meant, are easy to follow and give people realistic checking responsibilities. Read them together.

**The placeholders:** {{business.name}} means “insert the business name from the form”. The templates follow the project's existing naming pattern. They keep changing client details separate from the reusable wording. We have checked a neutral substitution example; this does not connect the live form.

The business name and description have matching form fields. Other details need selected or confirmed answers, and some need specific setup fields. For example, a writing-style answer does not automatically set a whole account's tone, and a storage answer does not identify a knowledge record or save method. The [background field map](FORM_FIELD_MAP_v0.1_Review.json) records these gaps.

**Recommendation:** Review the wording first, correct anything unclear, then agree a separate small form-generation step against the checked field map. This avoids changing the form before the output is settled; automatic filling still needs implementation and permission checks.

**Question:** What would you change in these two templates, or do you accept this exact wording for the client starting point?

Wording agreement would settle these two files as the basis for later client setup. It would not approve form changes, automatic generation, new fields, account application, real client data, live practice or publication. The form has not been connected to these templates. Missing answers must never be guessed. The full wording has not been tried in a client account or checked against that account's actual input limit.

[Background, sources and checks](BACKGROUND_REVIEW.md)
