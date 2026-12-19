<div align="center">

# Anuarth Rincón

**Systems Engineer · Full-Stack & Backend Developer**

Santa Marta, Colombia · Open to new opportunities

[Portfolio](https://anuarthr.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/anuarthrincong/) · [Email](mailto:anuarthrincongonzalez@gmail.com)

</div>

## About me

I am a Systems Engineer from Universidad del Magdalena and a full-stack developer with production experience. I build REST APIs with NestJS, Django and Spring Boot, web frontends with React and Next.js, and Android apps with React Native, with a focus on secure APIs, automated testing and CI/CD.

I am now focused on bringing language models into real products: LLM assistants that answer in a structured schema, evaluated against test sets, guarded against prompt injection and monitored in production, and MCP servers that connect assistants like Claude to my own APIs.

## Experience

**Full-Stack Software Developer at Quéjate** · Mar 2026 – Oct 2026 (professional internship from Jul 2026)

- Migrated a live platform's backend from two Next.js apps to a single NestJS service (TypeScript, Prisma, PostgreSQL), incrementally and without changing the 43 endpoints used by the published mobile app.
- Built and shipped the Android app on Google Play (React Native, Expo), with Google sign-in, a multi-step complaint form, map location and push notifications.
- Ran an OWASP API Security Top 10 audit across four repositories and documented 28 findings; shipped production fixes for issues including unauthenticated routes and a privilege escalation, and added rate limiting.
- Brought the backend to 3,861 automated tests (Jest) with 99% line coverage, and set up CI/CD in GitHub Actions with dependency auditing and secret scanning.
- Ran the infrastructure (Docker on Render, Neon, AWS S3, Vercel) and coordinated AI coding agents (Claude Code), owning decisions, merges and production testing across 158 pull requests.

## Featured projects

- **[FindMyWorker](https://find-my-worker-frontend.vercel.app)**: live home services marketplace in Santa Marta. Natural-language search with TF-IDF, PostGIS and spelling correction took searches with no results from 18% to 0% and NDCG@5 from 0.48 to 0.76. An LLM assistant (gpt-oss on Groq) turns a description of the problem into a search: it gets the trade right on 100% of the test set and lifts NDCG@5 from 0.57 to 0.80, and none of the 21 prompt-injection test attacks got what it asked for. Also real-time chat, escrow payments, an AI quality panel and an MCP server. Python, Django, React, Redis, WebSockets. [Backend](https://github.com/anuarthr/FindMyWorkerBackend) · [Frontend](https://github.com/anuarthr/FindMyWorkerFrontend)
- **AeroMagdalena**: full-stack booking system for a regional airline. REST API in Java with Spring Boot 3, JWT, roles, OpenAPI and Docker, and a React and TypeScript SPA with the full booking flow. [Backend](https://github.com/anuarthr/aeromagdalena-backend-v2) · [Frontend](https://github.com/anuarthr/aeromagdalena-frontend-v2)
- **[API security project](https://github.com/anuarthr/api-security-project)**: analysis, exploitation and mitigation of the vulnerabilities in a deliberately vulnerable REST API, following the OWASP API Security Top 10 (2023).

## Tech stack

**Backend**

[![Backend](https://skillicons.dev/icons?i=ts,nodejs,nestjs,py,django,java,spring,prisma)](https://skillicons.dev)

**Frontend & Mobile** (React Native and Expo for Android)

[![Frontend](https://skillicons.dev/icons?i=react,nextjs,tailwind,html,css)](https://skillicons.dev)

**Databases**

[![Databases](https://skillicons.dev/icons?i=postgres,redis)](https://skillicons.dev)

PostGIS for geospatial search.

**Cloud, DevOps & Testing**

[![DevOps](https://skillicons.dev/icons?i=docker,githubactions,aws,vercel,git,jest)](https://skillicons.dev)

Also Render and Neon.

**AI & ML**

[![AI and ML](https://skillicons.dev/icons?i=py,sklearn)](https://skillicons.dev)

LLMs (Groq, gpt-oss) · MCP · structured output (JSON Schema) · LLM evaluation · prompt-injection guardrails · recommender systems (TF-IDF)
