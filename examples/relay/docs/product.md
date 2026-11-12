# Relay — product

## Result
A durable worker can receive a question, process it in small sub-steps, checkpoint after each step, survive a
restart and resume without applying the same effect twice.

## First slice
A JSON state file, an inbox, two sub-steps (`collect`, `synthesize`), an effect log and a CLI.

## Non-goals
- A real model call, a real research pipeline or a network service.
- A scheduler, a queue broker or a database.
- Multi-user access and credentials.
- A UI.
