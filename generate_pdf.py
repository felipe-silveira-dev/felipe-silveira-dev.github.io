#!/usr/bin/env python3
"""
Gera o CURRICULO.pdf vetorial em exatamente 2 páginas A4 usando PyCairo.
"""
import cairo

PAGE_WIDTH = 595.28
PAGE_HEIGHT = 841.89
MARGIN_LEFT = 40.0
MARGIN_RIGHT = 40.0
MARGIN_TOP = 40.0
MARGIN_BOTTOM = 40.0
CONTENT_WIDTH = PAGE_WIDTH - MARGIN_LEFT - MARGIN_RIGHT

# Cores
COLOR_PRIMARY = (15/255, 45/255, 89/255)       # #0f2d59
COLOR_SECONDARY = (26/255, 86/255, 219/255)    # #1a56db
COLOR_TEXT = (31/255, 41/255, 55/255)          # #1f2937
COLOR_MUTED = (75/255, 85/255, 99/255)         # #4b5563
COLOR_BORDER = (229/255, 231/255, 235/255)     # #e5e7eb
COLOR_CARD_BG = (248/255, 250/255, 252/255)    # #f8fafc

class PDFResumeGenerator:
    def __init__(self, filename):
        self.filename = filename
        self.surface = cairo.PDFSurface(filename, PAGE_WIDTH, PAGE_HEIGHT)
        self.ctx = cairo.Context(self.surface)
        self.y = MARGIN_TOP

    def set_font(self, size=10, bold=False, italic=False):
        weight = cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL
        slant = cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL
        self.ctx.select_font_face("Sans", slant, weight)
        self.ctx.set_font_size(size)

    def draw_text(self, text, x, y, color=COLOR_TEXT):
        self.ctx.set_source_rgb(*color)
        self.ctx.move_to(x, y)
        self.ctx.show_text(text)

    def wrap_text(self, text, max_width):
        words = text.split(" ")
        lines = []
        current_line = []
        for word in words:
            test_line = " ".join(current_line + [word])
            extents = self.ctx.text_extents(test_line)
            if extents.width <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(" ".join(current_line))
                current_line = [word]
        if current_line:
            lines.append(" ".join(current_line))
        return lines

    def print_wrapped_line(self, text, x, max_width, line_height=13, color=COLOR_TEXT):
        lines = self.wrap_text(text, max_width)
        for line in lines:
            self.draw_text(line, x, self.y, color)
            self.y += line_height

    def print_bullet(self, bold_prefix, text, x=MARGIN_LEFT, max_width=CONTENT_WIDTH, line_height=12.5):
        bullet = "• "
        self.set_font(size=9.5, bold=True)
        self.ctx.set_source_rgb(*COLOR_SECONDARY)
        self.ctx.move_to(x, self.y)
        self.ctx.show_text(bullet)

        indent = 12
        full_text = f"{bold_prefix} {text}" if bold_prefix else text
        lines = self.wrap_text(full_text, max_width - indent)

        first_line = True
        for line in lines:
            if first_line and bold_prefix:
                # Render prefix bold, then remainder normal
                self.set_font(size=9.5, bold=True)
                prefix_ext = self.ctx.text_extents(bold_prefix + " ")
                self.draw_text(bold_prefix + " ", x + indent, self.y, COLOR_PRIMARY)

                rem_text = line[len(bold_prefix):].strip()
                self.set_font(size=9.5, bold=False)
                self.draw_text(rem_text, x + indent + prefix_ext.x_advance, self.y, COLOR_TEXT)
                first_line = False
            else:
                self.set_font(size=9.5, bold=False)
                self.draw_text(line, x + indent, self.y, COLOR_TEXT)
            self.y += line_height

    def section_header(self, title):
        self.y += 6
        self.set_font(size=11, bold=True)
        self.draw_text(title.upper(), MARGIN_LEFT, self.y, COLOR_PRIMARY)
        self.y += 4

        # Linha divisória
        self.ctx.set_source_rgb(*COLOR_BORDER)
        self.ctx.set_line_width(1.0)
        self.ctx.move_to(MARGIN_LEFT, self.y)
        self.ctx.line_to(PAGE_WIDTH - MARGIN_RIGHT, self.y)
        self.ctx.stroke()
        self.y += 12

    def render_page_1(self):
        # Header
        self.set_font(size=20, bold=True)
        self.draw_text("FELIPE SILVEIRA", MARGIN_LEFT, self.y, COLOR_PRIMARY)
        self.y += 15

        self.set_font(size=10.5, bold=True)
        self.draw_text("Engenheiro de Software | Desenvolvimento, Dados e Inteligência Artificial", MARGIN_LEFT, self.y, COLOR_SECONDARY)
        self.y += 13

        self.set_font(size=8.5, bold=False)
        contacts = "Jundiaí – SP, Brasil  |  felipesilveirasp@gmail.com  |  linkedin.com/in/felipesilveirasp  |  github.com/felipe-silveira-dev"
        self.draw_text(contacts, MARGIN_LEFT, self.y, COLOR_MUTED)
        self.y += 8

        # Linha de cabeçalho
        self.ctx.set_source_rgb(*COLOR_PRIMARY)
        self.ctx.set_line_width(2.0)
        self.ctx.move_to(MARGIN_LEFT, self.y)
        self.ctx.line_to(PAGE_WIDTH - MARGIN_RIGHT, self.y)
        self.ctx.stroke()
        self.y += 12

        # Resumo Profissional
        self.section_header("Resumo Profissional")
        self.set_font(size=9.5, bold=False)
        resumo_p1 = (
            "Profissional de tecnologia com cerca de 4 anos de experiência em engenharia de software, atuando na "
            "construção, evolução e sustentação de sistemas web e APIs de alta escala. Sólido domínio em PHP (Laravel), "
            "Node.js, NestJS, React e TypeScript, além de consistente vivência com bancos relacionais e NoSQL (MySQL, "
            "PostgreSQL, SQL Server e MongoDB)."
        )
        self.print_wrapped_line(resumo_p1, MARGIN_LEFT, CONTENT_WIDTH, line_height=13)
        self.y += 4

        resumo_p2 = (
            "Forte atuação na investigação de gargalos de performance, resolução de consultas N+1, otimização de queries SQL "
            "complexas e refatoração de sistemas legados orientada a Design Patterns (Strategy) e princípios SOLID. "
            "Experiência com PWAs, armazenamento local (IndexedDB) e sincronização offline. Graduando em Engenharia da "
            "Computação, integrando IA generativa e agentes autônomos ao fluxo de desenvolvimento (requisitos, código, testes e docs)."
        )
        self.print_wrapped_line(resumo_p2, MARGIN_LEFT, CONTENT_WIDTH, line_height=13)
        self.y += 8

        # Competências Técnicas
        self.section_header("Competências Técnicas")
        skills = [
            ("Backend & Linguagens:", "PHP, Laravel, Node.js, NestJS, TypeScript, JavaScript, Python, APIs REST, MVC."),
            ("Bancos de Dados & SQL:", "MySQL, PostgreSQL, SQL Server, MongoDB, otimização SQL, consultas N+1, índices."),
            ("Frontend & Web:", "React, TypeScript, PWA, IndexedDB, Livewire, Blade, componentes reutilizáveis, Tailwind."),
            ("Engenharia de Software:", "SOLID, Design Patterns (Strategy, Factory), testes unitários, refatoração de legados."),
            ("Infraestrutura & DevOps:", "Docker, AWS, Nginx, Git, observabilidade, Sentry, logs e métricas de desempenho."),
            ("Inteligência Artificial:", "Desenvolvimento assistido por IA generativa, agentes autônomos e automação de engenharia.")
        ]

        col_w = (CONTENT_WIDTH - 12) / 2
        for i in range(0, len(skills), 2):
            s1_title, s1_desc = skills[i]
            s2_title, s2_desc = skills[i+1] if i+1 < len(skills) else ("", "")

            row_y = self.y
            # Box 1
            self.set_font(size=9, bold=True)
            self.draw_text(s1_title, MARGIN_LEFT, row_y, COLOR_PRIMARY)
            self.set_font(size=8.5, bold=False)
            lines1 = self.wrap_text(s1_desc, col_w)
            curr_y1 = row_y + 11
            for l in lines1:
                self.draw_text(l, MARGIN_LEFT, curr_y1, COLOR_MUTED)
                curr_y1 += 11

            # Box 2
            curr_y2 = row_y + 11
            if s2_title:
                self.set_font(size=9, bold=True)
                self.draw_text(s2_title, MARGIN_LEFT + col_w + 12, row_y, COLOR_PRIMARY)
                self.set_font(size=8.5, bold=False)
                lines2 = self.wrap_text(s2_desc, col_w)
                for l in lines2:
                    self.draw_text(l, MARGIN_LEFT + col_w + 12, curr_y2, COLOR_MUTED)
                    curr_y2 += 11

            self.y = max(curr_y1, curr_y2) + 5

        self.y += 6

        # Experiência Profissional (Eduzz)
        self.section_header("Experiência Profissional")

        # Eduzz Header
        self.set_font(size=11, bold=True)
        self.draw_text("Eduzz", MARGIN_LEFT, self.y, COLOR_SECONDARY)
        self.set_font(size=10, bold=True)
        self.draw_text(" | Desenvolvedor Full Stack", MARGIN_LEFT + 38, self.y, COLOR_PRIMARY)

        date_text = "2022 – Atualmente"
        self.set_font(size=9, bold=True)
        dt_ext = self.ctx.text_extents(date_text)
        self.draw_text(date_text, PAGE_WIDTH - MARGIN_RIGHT - dt_ext.width, self.y, COLOR_MUTED)
        self.y += 12

        self.set_font(size=9, bold=False, italic=True)
        self.draw_text("Ecossistema web de alta escala para os segmentos de marketing digital e educação.", MARGIN_LEFT, self.y, COLOR_MUTED)
        self.y += 12

        eduzz_bullets = [
            ("Otimização de performance & SQL:", "identificação e eliminação de problemas de consultas N+1, otimização de queries analíticas, índices e melhoria sensível do throughput de banco de dados sob carga."),
            ("Refatoração de sistemas:", "reestruturação de funcionalidades core e endpoints críticos utilizando Design Pattern Strategy e princípios SOLID para aumentar manutenibilidade, testabilidade e eficiência."),
            ("Desenvolvimento full stack:", "implementação e evolução de funcionalidades ponta a ponta e interfaces com PHP, Laravel, Node.js, NestJS, React e TypeScript."),
            ("Engenharia de dados:", "modelagem relacional e NoSQL, migrações, queries analíticas e evolução de esquemas em MySQL, PostgreSQL, SQL Server e MongoDB."),
            ("Integração de microsserviços:", "desenvolvimento e sustentação de APIs REST e integrações resilientes entre microsserviços e mecanismos heterogêneos de persistência."),
            ("Engenharia assistida por IA:", "adoção diária de ferramentas de IA generativa e agentes autônomos para apoiar análise de requisitos, testes automatizados e documentação técnica.")
        ]
        for pref, desc in eduzz_bullets:
            self.print_bullet(pref, desc, x=MARGIN_LEFT, max_width=CONTENT_WIDTH, line_height=12)

        self.y += 3
        self.set_font(size=8.5, bold=True)
        self.draw_text("Tecnologias: ", MARGIN_LEFT, self.y, COLOR_PRIMARY)
        tech_ext = self.ctx.text_extents("Tecnologias: ")
        self.set_font(size=8.5, bold=False)
        self.draw_text("PHP, Laravel, Node.js, NestJS, React, TypeScript, MySQL, PostgreSQL, SQL Server, MongoDB, Docker, AWS.", MARGIN_LEFT + tech_ext.x_advance, self.y, COLOR_MUTED)

        # Fim da Página 1
        self.surface.show_page()

    def render_page_2(self):
        self.y = MARGIN_TOP

        self.section_header("Experiência Profissional (Continuação)")

        # AlpaClass
        self.set_font(size=11, bold=True)
        self.draw_text("AlpaClass", MARGIN_LEFT, self.y, COLOR_SECONDARY)
        self.set_font(size=10, bold=True)
        self.draw_text(" | Desenvolvimento de Plataforma Educacional", MARGIN_LEFT + 58, self.y, COLOR_PRIMARY)

        date_text = "Experiência Profissional"
        self.set_font(size=9, bold=True)
        dt_ext = self.ctx.text_extents(date_text)
        self.draw_text(date_text, PAGE_WIDTH - MARGIN_RIGHT - dt_ext.width, self.y, COLOR_MUTED)
        self.y += 12

        self.set_font(size=9, bold=False, italic=True)
        self.draw_text("Plataforma educacional com foco na entrega e consumo contínuo de conteúdos em vídeo.", MARGIN_LEFT, self.y, COLOR_MUTED)
        self.y += 12

        alpa_bullets = [
            ("PWA & Offline-First:", "desenvolvimento de aplicação PWA com React, implementando estratégias de cache e armazenamento local com IndexedDB para viabilizar download e reprodução de vídeos sem conexão."),
            ("APIs em Node.js:", "implementação de endpoints REST para gerenciamento de usuários, conteúdos e controle de permissões."),
            ("Resolução de problemas de conectividade:", "diagnóstico e solução de concorrências, falhas de sincronização e gerenciamento de fila de downloads em redes móveis instáveis."),
            ("Integração de streaming:", "conexão com provedores de mídia garantindo entrega rápida e segura de vídeo.")
        ]
        for pref, desc in alpa_bullets:
            self.print_bullet(pref, desc, x=MARGIN_LEFT, max_width=CONTENT_WIDTH, line_height=12)

        self.y += 3
        self.set_font(size=8.5, bold=True)
        self.draw_text("Tecnologias: ", MARGIN_LEFT, self.y, COLOR_PRIMARY)
        tech_ext = self.ctx.text_extents("Tecnologias: ")
        self.set_font(size=8.5, bold=False)
        self.draw_text("React, Node.js, JavaScript, PWA, APIs REST, IndexedDB, Streaming de Vídeo.", MARGIN_LEFT + tech_ext.x_advance, self.y, COLOR_MUTED)
        self.y += 16

        # BucoApp
        self.set_font(size=11, bold=True)
        self.draw_text("BucoApp", MARGIN_LEFT, self.y, COLOR_SECONDARY)
        self.set_font(size=10, bold=True)
        self.draw_text(" | Desenvolvedor Full Stack", MARGIN_LEFT + 55, self.y, COLOR_PRIMARY)

        date_text = "2022 – 2023"
        self.set_font(size=9, bold=True)
        dt_ext = self.ctx.text_extents(date_text)
        self.draw_text(date_text, PAGE_WIDTH - MARGIN_RIGHT - dt_ext.width, self.y, COLOR_MUTED)
        self.y += 12

        self.set_font(size=9, bold=False, italic=True)
        self.draw_text("Aplicação web para profissionais das áreas médica e odontológica.", MARGIN_LEFT, self.y, COLOR_MUTED)
        self.y += 12

        buco_bullets = [
            ("Modernização e sustentação:", "refatoração e modernização de componentes legados focando em desacoplamento e manutenibilidade."),
            ("Qualidade e confiabilidade:", "adoção de princípios SOLID e implementação de testes unitários para garantir estabilidade das entregas.")
        ]
        for pref, desc in buco_bullets:
            self.print_bullet(pref, desc, x=MARGIN_LEFT, max_width=CONTENT_WIDTH, line_height=12)

        self.y += 3
        self.set_font(size=8.5, bold=True)
        self.draw_text("Tecnologias: ", MARGIN_LEFT, self.y, COLOR_PRIMARY)
        tech_ext = self.ctx.text_extents("Tecnologias: ")
        self.set_font(size=8.5, bold=False)
        self.draw_text("PHP, Laravel, MySQL, PostgreSQL, Bootstrap, Git, Nginx.", MARGIN_LEFT + tech_ext.x_advance, self.y, COLOR_MUTED)
        self.y += 16

        # Projeto em Destaque
        self.section_header("Projeto em Destaque")
        self.set_font(size=10.5, bold=True)
        self.draw_text("Sistema PDV para Lojas de Discos", MARGIN_LEFT, self.y, COLOR_PRIMARY)

        tag = "Projeto Autoral em Desenvolvimento"
        self.set_font(size=8.5, bold=True)
        tag_ext = self.ctx.text_extents(tag)
        self.draw_text(tag, PAGE_WIDTH - MARGIN_RIGHT - tag_ext.width, self.y, COLOR_SECONDARY)
        self.y += 12

        pdv_bullets = [
            ("Concepção de PDV especializado:", "sistema de ponto de venda sob medida para lojas independentes de vinil, englobando catálogo, precificação, frente de caixa e estoque."),
            ("Integração com API Discogs:", "consulta e enriquecimento automatizado dos metadados de álbuns, artistas e edições de discos."),
            ("Arquitetura modular no backend:", "estruturação orientada a módulos com NestJS, facilitando manutenção, testes e desacoplamento de domínios.")
        ]
        for pref, desc in pdv_bullets:
            self.print_bullet(pref, desc, x=MARGIN_LEFT, max_width=CONTENT_WIDTH, line_height=12)

        self.y += 3
        self.set_font(size=8.5, bold=True)
        self.draw_text("Tecnologias: ", MARGIN_LEFT, self.y, COLOR_PRIMARY)
        tech_ext = self.ctx.text_extents("Tecnologias: ")
        self.set_font(size=8.5, bold=False)
        self.draw_text("NestJS, TypeScript, React, PostgreSQL, TypeORM, APIs REST.", MARGIN_LEFT + tech_ext.x_advance, self.y, COLOR_MUTED)
        self.y += 18

        # Formação Acadêmica
        self.section_header("Formação Acadêmica")
        self.set_font(size=10, bold=True)
        self.draw_text("Bacharelado em Engenharia da Computação", MARGIN_LEFT, self.y, COLOR_PRIMARY)
        f_date = "2023 – 2027 (Previsão de conclusão)"
        self.set_font(size=8.5, bold=True)
        f_ext = self.ctx.text_extents(f_date)
        self.draw_text(f_date, PAGE_WIDTH - MARGIN_RIGHT - f_ext.width, self.y, COLOR_MUTED)
        self.y += 11
        self.set_font(size=9, bold=False)
        self.draw_text("Centro Universitário União das Américas (UNIAMÉRICA-DESCOMPLICA)", MARGIN_LEFT, self.y, COLOR_MUTED)
        self.y += 18

        # Certificações
        self.section_header("Certificações & Qualificações")
        self.set_font(size=9.5, bold=True)
        self.draw_text("Stripe Professional Payments Developer", MARGIN_LEFT, self.y, COLOR_PRIMARY)
        self.set_font(size=8.5, bold=False)
        self.draw_text(" — Stripe (Junho de 2026 – Junho de 2028)", MARGIN_LEFT + 195, self.y, COLOR_MUTED)
        self.y += 13

        self.set_font(size=9.5, bold=True)
        self.draw_text("Desenvolvedor Web Full Stack", MARGIN_LEFT, self.y, COLOR_PRIMARY)
        self.set_font(size=8.5, bold=False)
        self.draw_text(" — Generation Brasil (Junho de 2022 | Competências: Java e React)", MARGIN_LEFT + 150, self.y, COLOR_MUTED)
        self.y += 18

        # Idiomas
        self.section_header("Idiomas")
        self.set_font(size=9.5, bold=True)
        self.draw_text("Português:", MARGIN_LEFT, self.y, COLOR_PRIMARY)
        self.set_font(size=9, bold=False)
        self.draw_text("Nativo", MARGIN_LEFT + 55, self.y, COLOR_MUTED)

        self.set_font(size=9.5, bold=True)
        self.draw_text("Inglês:", MARGIN_LEFT + 140, self.y, COLOR_PRIMARY)
        self.set_font(size=9, bold=False)
        self.draw_text("Intermediário (leitura e escrita técnica com desenvoltura)", MARGIN_LEFT + 175, self.y, COLOR_MUTED)

        self.surface.show_page()

    def generate(self):
        self.render_page_1()
        self.render_page_2()
        self.surface.finish()
        print(f"PDF gerado com sucesso: {self.filename}")

if __name__ == "__main__":
    gen = PDFResumeGenerator("CURRICULO.pdf")
    gen.generate()
