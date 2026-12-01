"""Gera o currículo front-end (PT e EN) em HTML e PDF.

Uso:  python cv/build.py
Edite o conteúdo em CONTENT abaixo e rode de novo.
Os PDFs saem em assets/.
"""
import html
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent
ASSETS = ROOT.parent / "assets"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

CONTACT = "+55 (31) 98216-0678 | ana-judth@hotmail.com | Belo Horizonte, MG | linkedin.com/in/ana-judith-7955031ab | github.com/anajudith"

CONTENT = {
    "pt": {
        "file": "Ana_Judith_Curriculo_Frontend_PT",
        "title": "Engenheira Front-End",
        "contact": CONTACT,
        "h": {"summary": "Resumo", "edu": "Formação", "skills": "Habilidades técnicas", "exp": "Experiência"},
        "summary": (
            "Engenheira Front-End com mais de 5 anos de experiência em <b>React, TypeScript e Next.js</b>, atuando como principal "
            "referência técnica de front-end em plataformas críticas de bancos digitais e fintechs. Experiência em definição de "
            "arquitetura front-end, design systems e bibliotecas de componentes reutilizáveis, migração e modernização de aplicações "
            "legadas, performance e qualidade (testes unitários e end-to-end, code review e observabilidade). Colaboração próxima com "
            "times de backend, inteligência artificial e produto, com sólida visão de integração de APIs. Uso ferramentas de IA "
            "(Claude, Codex) no dia a dia como apoio à produtividade e à qualidade de código."
        ),
        "edu": [
            ("Pós-graduação em Arquitetura de Software Distribuído", "PUC Minas", "em fase de conclusão"),
            ("Bacharelado em Sistemas de Informação", "PUC Minas", "2023"),
        ],
        "skills": [
            ("Front-end", "React 19 (Hooks, Context API, Suspense), Next.js, TypeScript, JavaScript (ES6+), HTML5, CSS3, Redux, Angular"),
            ("Estilização & Design Systems", "Tailwind CSS, Styled-Components, Atomic Design, bibliotecas internas de componentes reutilizáveis"),
            ("Arquitetura & Build", "Arquitetura front-end, Webpack, modernização de legado, separação de monorepo em repositórios independentes"),
            ("Testes & Qualidade", "Jest (unitários), Cypress (end-to-end), code review"),
            ("Observabilidade", "Dynatrace, Datadog, Argo"),
            ("APIs & Integração", "REST, GraphQL, Swagger/OpenAPI, Postman, RabbitMQ · backend com Java 21, Spring Boot (microsserviços) e .NET Core"),
            ("Cloud & DevOps", "Azure (pipelines de CI/CD), Docker, Kubernetes, Argo CD"),
            ("IA no desenvolvimento", "Claude (skills personalizadas para padrão de código, code review e detecção de bugs), Codex, GitHub Copilot, integração de LLM em produto"),
        ],
        "exp": [
            ("PicPay Bank", "Engenheira Front-End · Crédito", "São Paulo, Brasil", "Fev 2025 – Ago 2026", [
                "Única engenheira front-end web no departamento de Crédito de um banco digital que atende milhões de clientes, responsável pelo desenvolvimento e evolução de plataformas internas.",
                "Liderei o front-end de um produto de análise de crédito integrado com IA, construído com <b>Next.js</b>, melhorando o fluxo de trabalho dos analistas e aumentando a capacidade operacional de avaliações.",
                "Responsável pela plataforma <b>Credit Desk</b>, utilizada pela alta direção para gerenciar limites de crédito e consultar dados financeiros consolidados (dívidas, ativos, exposição e histórico).",
                "Conduzi a migração das aplicações para o <b>React 19</b> logo após a versão estabilizar, do levantamento dos breaking changes à adoção de Suspense por seção para carregamento progressivo em telas com múltiplas fontes de dados.",
                "Migrei a aplicação de um monorepo para repositório próprio, tornando manutenção e deploy mais previsíveis e melhorando desempenho e estabilidade.",
                "Desenvolvimento de aplicações escaláveis com React e TypeScript em ambiente bancário regulado, com dados financeiros sensíveis, priorizando desempenho, usabilidade e manutenibilidade.",
                "Observabilidade e monitoramento de performance com Dynatrace e Argo; testes unitários com Jest e end-to-end com Cypress.",
                "IA aplicada à engenharia: criei <b>skills personalizadas no Claude</b> que garantem o padrão de construção do time, fazem code review automatizado e apontam bugs antes do PR; uso diário de Claude e Codex para acelerar entregas sem abrir mão da qualidade.",
                "Integração de APIs REST em colaboração próxima com times de backend e IA, contribuindo também em endpoints documentados em Swagger/OpenAPI.",
            ]),
            ("Localiza&Co", "Engenheira Front-End · Unidade de Negócio Financeira", "Belo Horizonte, Brasil", "Jan 2024 – Fev 2025", [
                "Única engenheira front-end da unidade e principal referência técnica de front-end, liderando múltiplas iniciativas estratégicas.",
                "Definição de arquitetura front-end e estruturação de projetos do zero com <b>React, TypeScript e Webpack</b>.",
                "Construção de uma aplicação integrada a um motor de análise que avalia toda a base de ativos da empresa, gerando métricas-chave para decisões estratégicas.",
                "Padrões modernos com React Hooks e Context API, com foco em performance, manutenibilidade e experiência do desenvolvedor.",
                "Contribuição para roadmaps de modernização de aplicações legadas, definindo prioridades técnicas.",
                "Documentação técnica e diretrizes de projeto para onboarding; apoio a outros times React na resolução de problemas complexos.",
                "Monitoramento com Datadog (dashboards e alertas), testes com Jest e deploys/pipelines de CI/CD na Azure.",
                "Uso do <b>GitHub Copilot</b> no dia a dia para acelerar componentes, testes unitários e refatorações de legado, ganhando velocidade de entrega com qualidade.",
            ]),
            ("QESH", "Engenheira Front-End", "Belo Horizonte, Brasil", "Mar 2023 – Fev 2024", [
                "Desenvolvimento de uma plataforma bancária digital personalizável (white-label) utilizada por múltiplos clientes financeiros.",
                "Fluxos de onboarding e operacionais para clientes pessoa física (B2C) e corporativos (B2B).",
                "Participação na criação de um <b>framework interno de componentes</b> para padronizar a interface e acelerar a escalabilidade do produto.",
                "Interfaces responsivas e componentes reutilizáveis com React, TypeScript e Tailwind; testes end-to-end com Cypress.",
                "Adotei o <b>GitHub Copilot</b> cedo no fluxo de desenvolvimento para acelerar a criação de componentes e testes.",
            ]),
            ("dti digital", "Desenvolvedora Front-End", "Belo Horizonte, Brasil", "Nov 2021 – Nov 2022", [
                "Desenvolvimento da plataforma de serviços financeiros do Banco FIDIS, instituição bancária da Stellantis.",
                "Aplicações escaláveis com React, arquitetura <b>Atomic Design</b> e Styled-Components, com foco em componentes reutilizáveis.",
                "Integração com APIs REST, uso de Swagger e Postman, code reviews e automação de testes com Cypress.",
            ]),
            ("Zup Innovation", "Estagiária Front-End", "Minas Gerais, Brasil", "Mar 2021 – Dez 2021", [
                "Estágio em front-end no StackSpot, plataforma enterprise da Zup cocriada com o Itaú Unibanco para padronizar e reutilizar arquitetura e componentes.",
                "Desenvolvimento de ferramentas internas com React, arquitetura baseada em componentes e primeiros testes unitários com Jest.",
            ]),
        ],
    },
    "en": {
        "file": "Ana_Judith_Resume_Frontend_EN",
        "title": "Front-End Engineer",
        "contact": CONTACT.replace("Belo Horizonte, MG", "Belo Horizonte, Brazil"),
        "h": {"summary": "Summary", "edu": "Education", "skills": "Technical skills", "exp": "Experience"},
        "summary": (
            "Front-End Engineer with 5+ years of experience in <b>React, TypeScript and Next.js</b>, serving as the main front-end "
            "technical reference on critical platforms for digital banks and fintechs. Experienced in front-end architecture, design "
            "systems and reusable component libraries, migrating and modernizing legacy applications, performance and quality "
            "(unit and end-to-end testing, code review and observability). Works closely with backend, AI and product teams, with a "
            "strong understanding of API integration. Uses AI tools (Claude, Codex) daily to boost productivity and code quality."
        ),
        "edu": [
            ("Postgraduate degree in Distributed Software Architecture", "PUC Minas", "finishing up"),
            ("Bachelor's degree in Information Systems", "PUC Minas", "2023"),
        ],
        "skills": [
            ("Front-end", "React 19 (Hooks, Context API, Suspense), Next.js, TypeScript, JavaScript (ES6+), HTML5, CSS3, Redux, Angular"),
            ("Styling & Design Systems", "Tailwind CSS, Styled-Components, Atomic Design, internal reusable component libraries"),
            ("Architecture & Build", "Front-end architecture, Webpack, legacy modernization, splitting a monorepo into independent repositories"),
            ("Testing & Quality", "Jest (unit), Cypress (end-to-end), code review"),
            ("Observability", "Dynatrace, Datadog, Argo"),
            ("APIs & Integration", "REST, GraphQL, Swagger/OpenAPI, Postman, RabbitMQ · backend with Java 21, Spring Boot (microservices) and .NET Core"),
            ("Cloud & DevOps", "Azure (CI/CD pipelines), Docker, Kubernetes, Argo CD"),
            ("AI in development", "Claude (custom skills for code standards, code review and bug detection), Codex, GitHub Copilot, LLM integration in products"),
        ],
        "exp": [
            ("PicPay Bank", "Front-End Engineer · Credit", "São Paulo, Brazil", "Feb 2025 – Aug 2026", [
                "Sole web front-end engineer in the Credit department of a digital bank serving millions of customers, responsible for building and evolving internal platforms.",
                "Led the front-end of an AI-integrated credit analysis product built with <b>Next.js</b>, improving analysts' workflow and increasing operational capacity for assessments.",
                "Owned <b>Credit Desk</b>, the platform senior leadership uses to manage credit limits and view consolidated financial data (debt, assets, exposure and history).",
                "Led the migration to <b>React 19</b> right after the release stabilized, from mapping breaking changes to adopting per-section Suspense for progressive loading on screens with multiple data sources.",
                "Moved the application from a monorepo to its own repository, making maintenance and deployments more predictable and improving performance and stability.",
                "Built scalable React and TypeScript applications in a regulated banking environment with sensitive financial data, prioritizing performance, usability and maintainability.",
                "Observability and performance monitoring with Dynatrace and Argo; unit tests with Jest and end-to-end tests with Cypress.",
                "AI-powered engineering: built <b>custom Claude skills</b> that enforce the team's coding standards, run automated code reviews and flag bugs before the PR; daily use of Claude and Codex to ship faster without compromising quality.",
                "Integrated REST APIs in close collaboration with backend and AI teams, also contributing to endpoints documented with Swagger/OpenAPI.",
            ]),
            ("Localiza&Co", "Front-End Engineer · Financial Business Unit", "Belo Horizonte, Brazil", "Jan 2024 – Feb 2025", [
                "Sole front-end engineer of the unit and its main front-end technical reference, leading multiple strategic initiatives.",
                "Defined the front-end architecture and set up projects from scratch with <b>React, TypeScript and Webpack</b>.",
                "Built an application integrated with an analysis engine that evaluates the company's entire asset base, producing key metrics for strategic decisions.",
                "Applied modern patterns with React Hooks and Context API, focusing on performance, maintainability and developer experience.",
                "Contributed to modernization roadmaps for legacy applications, setting technical priorities.",
                "Wrote technical documentation and project guidelines for onboarding; supported other React teams with complex problems.",
                "Monitoring with Datadog (dashboards and alerts), testing with Jest and deployments/CI/CD pipelines on Azure.",
                "Daily use of <b>GitHub Copilot</b> to speed up components, unit tests and legacy refactoring, increasing delivery speed while keeping quality high.",
            ]),
            ("QESH", "Front-End Engineer", "Belo Horizonte, Brazil", "Mar 2023 – Feb 2024", [
                "Built a customizable (white-label) digital banking platform used by multiple financial clients.",
                "Onboarding and operational flows for individual (B2C) and business (B2B) customers.",
                "Helped create an <b>internal component framework</b> to standardize the interface and speed up product scalability.",
                "Responsive interfaces and reusable components with React, TypeScript and Tailwind; end-to-end tests with Cypress.",
                "Early adopter of <b>GitHub Copilot</b> in the development workflow to speed up building components and tests.",
            ]),
            ("dti digital", "Front-End Developer", "Belo Horizonte, Brazil", "Nov 2021 – Nov 2022", [
                "Built the financial services platform for Banco FIDIS, Stellantis' bank.",
                "Scalable applications with React, <b>Atomic Design</b> and Styled-Components, focused on reusable components.",
                "REST API integration, Swagger and Postman, code reviews and test automation with Cypress.",
            ]),
            ("Zup Innovation", "Front-End Intern", "Minas Gerais, Brazil", "Mar 2021 – Dec 2021", [
                "Front-end internship on StackSpot, Zup's enterprise platform co-created with Itaú Unibanco to standardize and reuse architecture and components.",
                "Built internal tools with React, component-based architecture and first unit tests with Jest.",
            ]),
        ],
    },
}

CSS = """
@page { size: A4; margin: 14mm 15mm 13mm; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Lato", "Segoe UI", Arial, sans-serif; color: #222; font-size: 9.6pt; line-height: 1.42; }
h1 { font-size: 21pt; letter-spacing: .01em; font-weight: 900; }
.title { color: #2bb07f; font-weight: 700; font-size: 12.5pt; margin-top: 1px; }
.contact { border-top: 2.5px solid #2bb07f; margin-top: 6px; padding-top: 6px; color: #555; font-size: 8.1pt; }
h2 { color: #2bb07f; font-size: 11pt; text-transform: uppercase; font-weight: 800; letter-spacing: .02em;
     border-bottom: 1.5px solid #2bb07f; padding-bottom: 2px; margin: 13px 0 6px; }
p.summary { text-align: justify; }
.edu div { display: flex; justify-content: space-between; }
.edu span { color: #666; font-style: italic; }
.skills div { margin-bottom: 2px; }
.job { margin-bottom: 9px; }
.job-head { break-after: avoid; }
li { break-inside: avoid; }
h2 { break-after: avoid; }
.job-head { display: flex; justify-content: space-between; align-items: baseline; }
.job-head b { font-size: 10.4pt; }
.job-head .role { color: #2bb07f; font-weight: 700; }
.job-head span.when { color: #666; font-style: italic; font-size: 9pt; white-space: nowrap; }
.loc { color: #777; font-size: 8.8pt; }
ul { margin: 3px 0 0 15px; }
li { margin-bottom: 1.5px; }
li::marker { color: #2bb07f; }
"""


def build(c: dict, out_dir: pathlib.Path = ROOT) -> pathlib.Path:
    lang = c.get("lang", "pt")
    edu = "".join(f"<div><span style='font-style:normal;color:#222'>{html.escape(a)} — <b>{html.escape(b)}</b></span><span>{html.escape(d)}</span></div>" for a, b, d in c["edu"])
    skills = "".join(f"<div><b>{html.escape(k)}:</b> {html.escape(v)}</div>" for k, v in c["skills"])
    jobs = ""
    for company, role, loc, when, bullets in c["exp"]:
        items = "".join(f"<li>{b}</li>" for b in bullets)
        jobs += (f"<div class='job'><div class='job-head'><div><b>{html.escape(company)}</b> · <span class='role'>{html.escape(role)}</span>"
                 f" <span class='loc'>· {html.escape(loc)}</span></div><span class='when'>{when}</span></div><ul>{items}</ul></div>")
    doc = f"""<!DOCTYPE html><html lang="{ {'pt': 'pt-BR'}.get(lang, lang) }"><head><meta charset="utf-8">
<title>Ana Judith Alves Pereira — {c['title']}</title>
<link href="https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,400;0,700;0,900;1,400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<h1>ANA JUDITH ALVES PEREIRA</h1>
<div class="title">{c['title']}</div>
<div class="contact">{html.escape(c['contact'])}</div>
<h2>{c['h']['summary']}</h2><p class="summary">{c['summary']}</p>
<h2>{c['h']['edu']}</h2><div class="edu">{edu}</div>
<h2>{c['h']['skills']}</h2><div class="skills">{skills}</div>
<h2>{c['h']['exp']}</h2>{jobs}
</body></html>"""
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{c['file']}.html"
    out.write_text(doc, encoding="utf-8")
    return out


CONTENT["es"] = {
    "file": "Ana_Judith_CV_Frontend_ES",
    "title": "Ingeniera Front-End",
    "contact": CONTACT.replace("Belo Horizonte, MG", "Belo Horizonte, Brasil"),
    "h": {"summary": "Resumen", "edu": "Formación", "skills": "Habilidades técnicas", "exp": "Experiencia"},
    "summary": (
        "Ingeniera Front-End con más de 5 años de experiencia en <b>React, TypeScript y Next.js</b>, actuando como principal "
        "referente técnica de front-end en plataformas críticas de bancos digitales y fintechs. Experiencia en definición de "
        "arquitectura front-end, design systems y bibliotecas de componentes reutilizables, migración y modernización de "
        "aplicaciones legadas, rendimiento y calidad (pruebas unitarias y end-to-end, code review y observabilidad). "
        "Colaboración cercana con equipos de backend, inteligencia artificial y producto, con sólida visión de integración de "
        "APIs. Uso herramientas de IA (Claude, Codex) a diario como apoyo a la productividad y a la calidad del código."
    ),
    "edu": [
        ("Posgrado en Arquitectura de Software Distribuido", "PUC Minas", "por finalizar"),
        ("Licenciatura en Sistemas de Información", "PUC Minas", "2023"),
    ],
    "skills": [
        ("Front-end", "React 19 (Hooks, Context API, Suspense), Next.js, TypeScript, JavaScript (ES6+), HTML5, CSS3, Redux, Angular"),
        ("Estilos y Design Systems", "Tailwind CSS, Styled-Components, Atomic Design, bibliotecas internas de componentes reutilizables"),
        ("Arquitectura y Build", "Arquitectura front-end, Webpack, modernización de legado, separación de monorepo en repositorios independientes"),
        ("Pruebas y Calidad", "Jest (unitarias), Cypress (end-to-end), code review"),
        ("Observabilidad", "Dynatrace, Datadog, Argo"),
        ("APIs e Integración", "REST, GraphQL, Swagger/OpenAPI, Postman, RabbitMQ · backend con Java 21, Spring Boot (microservicios) y .NET Core"),
        ("Cloud y DevOps", "Azure (pipelines de CI/CD), Docker, Kubernetes, Argo CD"),
        ("IA en el desarrollo", "Claude (skills personalizadas para estándares de código, code review y detección de bugs), Codex, GitHub Copilot, integración de LLM en producto"),
    ],
    "exp": [
        ("PicPay Bank", "Ingeniera Front-End · Crédito", "São Paulo, Brasil", "Feb 2025 – Ago 2026", [
            "Única ingeniera front-end web en el área de Crédito de un banco digital con millones de clientes, responsable del desarrollo y la evolución de plataformas internas.",
            "Lideré el front-end de un producto de análisis de crédito integrado con IA, construido con <b>Next.js</b>, mejorando el flujo de trabajo de los analistas y aumentando la capacidad operativa de evaluaciones.",
            "Responsable de la plataforma <b>Credit Desk</b>, utilizada por la alta dirección para gestionar límites de crédito y consultar datos financieros consolidados (deudas, activos, exposición e historial).",
            "Lideré la migración de las aplicaciones a <b>React 19</b> justo después de su estabilización, desde el relevamiento de breaking changes hasta la adopción de Suspense por sección para carga progresiva en pantallas con múltiples fuentes de datos.",
            "Migré la aplicación de un monorepo a un repositorio propio, haciendo más previsibles el mantenimiento y los deploys y mejorando el rendimiento y la estabilidad.",
            "Desarrollo de aplicaciones escalables con React y TypeScript en un entorno bancario regulado, con datos financieros sensibles, priorizando rendimiento, usabilidad y mantenibilidad.",
            "Observabilidad y monitoreo de rendimiento con Dynatrace y Argo; pruebas unitarias con Jest y end-to-end con Cypress.",
            "IA aplicada a la ingeniería: creé <b>skills personalizadas en Claude</b> que garantizan los estándares de construcción del equipo, realizan code reviews automatizados y detectan bugs antes del PR; uso diario de Claude y Codex para acelerar entregas sin sacrificar calidad.",
            "Integración de APIs REST en estrecha colaboración con equipos de backend e IA, contribuyendo también en endpoints documentados con Swagger/OpenAPI.",
        ]),
        ("Localiza&Co", "Ingeniera Front-End · Unidad de Negocio Financiera", "Belo Horizonte, Brasil", "Ene 2024 – Feb 2025", [
            "Única ingeniera front-end de la unidad y principal referente técnica de front-end, liderando múltiples iniciativas estratégicas.",
            "Definición de la arquitectura front-end y estructuración de proyectos desde cero con <b>React, TypeScript y Webpack</b>.",
            "Construcción de una aplicación integrada a un motor de análisis que evalúa toda la base de activos de la empresa, generando métricas clave para decisiones estratégicas.",
            "Patrones modernos con React Hooks y Context API, con foco en rendimiento, mantenibilidad y experiencia del desarrollador.",
            "Contribución a roadmaps de modernización de aplicaciones legadas, definiendo prioridades técnicas.",
            "Documentación técnica y guías de proyecto para onboarding; apoyo a otros equipos de React en la resolución de problemas complejos.",
            "Monitoreo con Datadog (dashboards y alertas), pruebas con Jest y deploys/pipelines de CI/CD en Azure.",
            "Uso diario de <b>GitHub Copilot</b> para acelerar componentes, pruebas unitarias y refactorizaciones de legado, ganando velocidad de entrega con calidad.",
        ]),
        ("QESH", "Ingeniera Front-End", "Belo Horizonte, Brasil", "Mar 2023 – Feb 2024", [
            "Desarrollo de una plataforma bancaria digital personalizable (white-label) utilizada por múltiples clientes financieros.",
            "Flujos de onboarding y operativos para clientes personas físicas (B2C) y empresas (B2B).",
            "Participación en la creación de un <b>framework interno de componentes</b> para estandarizar la interfaz y acelerar la escalabilidad del producto.",
            "Interfaces responsivas y componentes reutilizables con React, TypeScript y Tailwind; pruebas end-to-end con Cypress.",
            "Adopté <b>GitHub Copilot</b> temprano en el flujo de desarrollo para acelerar la creación de componentes y pruebas.",
        ]),
        ("dti digital", "Desarrolladora Front-End", "Belo Horizonte, Brasil", "Nov 2021 – Nov 2022", [
            "Desarrollo de la plataforma de servicios financieros de Banco FIDIS, la institución bancaria de Stellantis.",
            "Aplicaciones escalables con React, arquitectura <b>Atomic Design</b> y Styled-Components, con foco en componentes reutilizables.",
            "Integración con APIs REST, uso de Swagger y Postman, code reviews y automatización de pruebas con Cypress.",
        ]),
        ("Zup Innovation", "Practicante Front-End", "Minas Gerais, Brasil", "Mar 2021 – Dic 2021", [
            "Prácticas de front-end en StackSpot, plataforma enterprise de Zup creada junto con Itaú Unibanco para estandarizar y reutilizar arquitectura y componentes.",
            "Desarrollo de herramientas internas con React, arquitectura basada en componentes y primeras pruebas unitarias con Jest.",
        ]),
    ],
}


def to_pdf(src: pathlib.Path, name: str, out_dir: pathlib.Path = ASSETS) -> pathlib.Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf = out_dir / f"{name}.pdf"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=8000", f"--print-to-pdf={pdf}", src.as_uri()],
                   check=True, capture_output=True)
    return pdf


if __name__ == "__main__":
    for lang, c in CONTENT.items():
        c["lang"] = lang
        print(to_pdf(build(c), c["file"]))
