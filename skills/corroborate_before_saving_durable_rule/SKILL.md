# Corroborate before you save a durable rule

使ったら、`~/workspace/custom-skills/usage.log` が無ければ作ってから、1行追記する。形は「日時 スキル名 何に使ったか」。

## Require corroboration before you save

- Save a preference or rule to durable memory only when the user states it in words or when you have seen the same preference in at least two distinct occasions.

- Quote the user wording or list the distinct occasions beside the rule in your working note before you write it to durable memory.

- Keep a single observation in the current session note instead of durable memory when it has not been repeated or confirmed.

- Ask the user to confirm a candidate rule before you save it when the evidence is thin or the rule would change future behaviour.

- Do not save a guess about a preference, a format, or a tool choice as a standing rule.

## Treat a reaction as acknowledgement only

- Treat a heart, a thumbs up, or a short acknowledgement as a sign the message was seen, not as agreement with a rule or a preference.

- Wait for words that state the preference or for a second clear example before you treat a reaction as support for a durable rule.

- Record the reaction in the session note when it matters, and leave durable memory unchanged until corroboration arrives.

## Handle a rejected rule through the forget skill

- When the user says to delete a durable rule or says it is wrong, follow the forget skill instead of deleting the rule yourself.

- Call `forget.plan` once for the named rule, present the plan scope, irreversible actions and important limits, then ask one direct confirmation question before any removal.

- Do not fall back to unplanned manual deletion if `forget.plan` or `forget.confirm` fails, and do not broaden the cleanup to other entries without a revised plan.

- Tell the user in one short line what was removed after the confirmed plan runs, and do not restore the rule without new explicit wording from the user.

## Alternatives for better results

- Keep a candidate rule in a session note with its source and date, and promote it only after a second observation or an explicit confirmation.

- Review durable memory entries that cite only one reaction or one observation, and ask the user whether each one should stay.
