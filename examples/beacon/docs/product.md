# Beacon — product

## Result
A support agent can open a ticket, list the open tickets and see that the service is healthy.

## Users and situation
A small support team. A client reports a problem by phone; the agent creates one ticket with a title and a
body. The list is the shared queue.

## First slice
`GET /health`, `POST /tickets`, `GET /tickets`, with validation and a smoke script.

## Non-goals
- Authentication, roles or multi-tenant isolation.
- Attachments, notifications, search or pagination.
- A database, a migration tool or a deployment pipeline.
- A UI. The API is the surface.
