# tuboplast_app.py
import json
import os
import streamlit as st
import uuid
from datetime import datetime

class TuboplastApp:
    def __init__(self):
        self.setup_page_config()
        self.initialize_session_state()
        self.load_templates()

    def setup_page_config(self):
        st.set_page_config(
            page_title="Тубопласт-Отрадное: AI Ассистент",
            page_icon="🏭",
            layout="wide",
            initial_sidebar_state="expanded"
        )

    def initialize_session_state(self):
        """Инициализация состояния сессии"""
        ss = st.session_state
        if 'final_prompt' not in ss:
            ss.final_prompt = ""
        if 'show_preview' not in ss:
            ss.show_preview = False
        if 'user_progress' not in ss:
            ss.user_progress = {
                'basics_completed': False,
                'sandbox_used': False,
                'templates_viewed': 0,
                'prompts_saved': 0,
                'efficiency_score': 0
            }
        if 'saved_prompts' not in ss:
            ss.saved_prompts = []
        if 'efficiency_data' not in ss:
            ss.efficiency_data = {
                'time_saved': 0,  # в минутах
                'documents_processed': 0,
                'errors_prevented': 0,
                'tasks_completed': 0
            }
        # Ensure optional keys used by UI exist
        if 'role_input' not in ss:
            ss.role_input = ""
        if 'context_input' not in ss:
            ss.context_input = ""
        if 'task_input' not in ss:
            ss.task_input = ""

    def load_templates(self):
        json_path = os.path.join(os.path.dirname(__file__), "templates.json")
        try:
            with open(json_path, "r", encoding="utf-8") as f:
                self.departments = json.load(f)
        except Exception as e:
            st.error(f"Ошибка загрузки templates.json: {e}")
            self.departments = {}

    # ---------------- UI render methods ----------------

    def render_sidebar(self):
        """Боковая панель навигации"""
        with st.sidebar:
            st.image("https://tuboplast-otradnoe.ru/assets/images/sprite/logo.svg#logo", width=200)
            st.title("🤖 AI Ассистент")

            selected_section = st.radio(
                "Разделы обучения:",
                ["🎯 Цели и KPI", "🎓 Основы промтинга", "🏗️ Песочница", "📚 Галерея шаблонов",
                 "💾 Мои промты", "📊 Эффективность", "🔍 Анализ промта"]
            )

            st.markdown("---")
            st.markdown("### 📈 Прогресс обучения")

            progress = st.session_state.user_progress
            efficiency = st.session_state.efficiency_data

            # safe conversion to int for boolean-like flags
            basics = 1 if progress.get('basics_completed') else 0
            sandbox = 1 if progress.get('sandbox_used') else 0
            templates_viewed_flag = 1 if progress.get('templates_viewed', 0) > 0 else 0

            st.metric("🎯 Освоено тем", f"{basics + sandbox + templates_viewed_flag}/3")
            st.metric("💾 Сохранено промтов", progress.get('prompts_saved', 0))
            st.metric("⏱️ Сэкономлено времени", f"{efficiency.get('time_saved', 0)} мин")
            st.metric("📄 Обработано документов", efficiency.get('documents_processed', 0))

            st.markdown("---")
            st.markdown("### 🏭 О предприятии")
            st.info(
                "**Тубопласт-Отрадное**\n\n"
                "Производство пластиковых туб\n\n"
                "**Цели внедрения ИИ:**\n"
                "• Ускорение процессов на 40%\n"
                "• Снижение брака на 30%\n"
                "• Рост OEE на 15%\n"
                "• Оптимизация затрат на 15%"
            )

        return selected_section

    def render_goals_section(self):
        st.header("🎯 Цели внедрения ИИ на Тубопласт-Отрадное")

        col1, col2 = st.columns([2, 1])

        with col1:
            st.subheader("🏆 Ключевые цели")
            goals = {
                "🚀 Ускорение процессов": [
                    "Переписка и документы - на 70% быстрее",
                    "Договора и отчетность - на 60% быстрее", 
                    "Реакция на запросы клиентов - на 50%"
                ],
                "⚙️ Оптимизация производства": [
                    "Планирование - на 80% точнее",
                    "Графики пополнения - автоматизация",
                    "Загрузка оборудования - оптимизация на 25%"
                ],
                "🎯 Качество решений": [
                    "Снабжение - экономия 8-15%",
                    "Продажи - рост маржинальности", 
                    "Маркетинг - точность аналитики",
                    "ОТК - снижение брака на 30%"
                ],
                "📉 Снижение потерь": [
                    "Ошибки - уменьшение на 60%",
                    "Потери сырья - снижение на 20%",
                    "Скорость реакции ×2"
                ],
                "🔍 Прозрачность": [
                    "Процессы - 100% отслеживаемость",
                    "Управляемость - владельческий контроль",
                    "Аналитика - реальное время"
                ]
            }
            for goal, items in goals.items():
                with st.expander(goal, expanded=False):
                    for item in items:
                        st.markdown(f"• {item}")

        with col2:
            st.subheader("📊 KPI Dashboard")
            kpis = {
                "Производственные": [
                    ("OEE", "+15%", "📈"),
                    ("Брак", "-30%", "📉"), 
                    ("Простои", "-25%", "⚡"),
                    ("Производительность", "+20%", "🚀")
                ],
                "Экономические": [
                    ("Себестоимость", "-8%", "💰"),
                    ("Затраты на закупки", "-12%", "📦"),
                    ("Маржинальность", "+5%", "💵"),
                    ("Рентабельность", "+10%", "📊")
                ],
                "Операционные": [
                    ("Время планирования", "-70%", "⏱️"),
                    ("Скорость документооборота", "-60%", "📄"),
                    ("Время реакции", "-50%", "⚡"),
                    ("Точность прогнозов", "+40%", "🎯")
                ]
            }
            for kpi_group, metrics in kpis.items():
                st.markdown(f"**{kpi_group}**")
                for metric, value, icon in metrics:
                    st.metric(metric, value, delta=icon)
                st.markdown("---")

    def render_basics_section(self):
        st.header("🎓 Основы промтинга для Тубопласт-Отрадное")
        tab1, tab2, tab3, tab4 = st.tabs(["🎭 Роль и контекст", "📋 Структура", "🎯 Примеры", "💡 Практика"])

        with tab1:
            st.subheader("Ключевые элементы эффективного промта")
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**🎭 Роль ИИ**")
                st.info("Для Тубопласт: инженер-технолог, планировщик, специалист ОТК, экономист по себестоимости, менеджер по закупкам")
                st.markdown("**🏭 Контекст предприятия**")
                st.warning("Всегда указывайте: конкретное оборудование, марки материалов, технологические параметры, производственные условия")
            with col2:
                st.markdown("**📊 Пример правильного подхода**")
                st.code(
            """🎭 Роль: Главный технолог с 15-летним опытом 
                  на производстве пластиковых туб
      
              🏭 Контекст: Линия экструзии Breyer коэкс, 
                 производство экструзионных пластиковых 
                 туб диаметром 40mm, сырье полиэтилен  
                 FB 2230 (БОРЕАЛИС),Концентрат М016104LЕ
                 (1060/1 снежно-белый) (ДЕНОВА)
      
              🎯 Задача: Проанализировать причины брака 
                 "непроплав горлышка"
      
              📋 Формат: Таблица с колонками:
                 - Вероятная причина
                 - Метод проверки  
                 - Решение
                 - Приоритет""",
                 language="text")

        with tab2:
            st.subheader("Структура C.R.E.A.T.E. для производства")
            
            structure = {
                "C": {
                    "name": "Контекст (Context)",
                    "description": "Производственные условия и ограничения",
                    "examples": [
                        "Оборудование: экструдер Breyer коэкс",
                        "Материал: FB 2230 (БОРЕАЛИС)", 
                        "Параметры: температура 210°C, давление 35 бар",
                        "Смена: 1, оператор Иванов"
                    ]
                },
                "R": {
                    "name": "Роль (Role)", 
                    "description": "Экспертиза и должность ИИ",
                    "examples": [
                        "Инженер-технолог 6 разряда",
                        "Специалист ОТК с сертификатом",
                        "Экономист по себестоимости",
                        "Планировщик производства"
                    ]
                },
                "E": {
                    "name": "Примеры (Examples)",
                    "description": "Конкретные данные и прецеденты",
                    "examples": [
                        "Исторические данные по браку",
                        "Технологические карты",
                        "Отчеты OEE за предыдущие периоды",
                        "Данные поставщиков"
                    ]
                },
                "A": {
                    "name": "Действие (Action)",
                    "description": "Четкая производственная задача", 
                    "examples": [
                        "Рассчитать оптимальный график",
                        "Проанализировать причины брака",
                        "Разработать технологическую карту",
                        "Спрогнозировать потребность в сырье"
                    ]
                },
                "T": {
                    "name": "Формат (Template)",
                    "description": "Структура выходных данных",
                    "examples": [
                        "Таблица с колонками...",
                        "Отчет по форме 8D",
                        "График Gantt", 
                        "Технологическая карта ГОСТ"
                    ]
                },
                "E": {
                    "name": "Ограничения (Exceptions)",
                    "description": "Условия и ограничения",
                    "examples": [
                        "Не учитывать оборудование на ТО",
                        "Учесть сезонные колебания",
                        "Ограничение по бюджету",
                        "Сроки поставки сырья"
                    ]
                }
            }
            
            for letter, data in structure.items():
                with st.expander(f"**{letter}. {data['name']}**", expanded=True):
                    st.write(data['description'])
                    st.markdown("**Примеры для Тубопласт:**")
                    for example in data['examples']:
                        st.markdown(f"• {example}")

        with tab3:
            st.subheader("Производственные кейсы")
            
            cases = {
                "Планирование": {
                    "bad": "Сделай график производства",
                    "good": """
🎭 Роль: Планировщик производства с учетом ТО и переналадок
🏭 Контекст: 3 линии экструзии, заказы ТУБ-001-020 на неделю
🎯 Задача: Оптимизировать последовательность запуска для минимизации времени переналадки
📋 Формат: Таблица с колонками: Линия, Заказ, Время начала, Время окончания, Переналадка
⚡ Ограничения: Учесть плановое ТО линии 2 в среду
                    """
                },
                "Качество": {
                    "bad": "Почему брак?",
                    "good": """
🎭 Роль: Специалист ОТК с экспертизой в полимерах  
🏭 Контекст: Брак 'непроплав' на линии Breyer коэкс, смена 1, FB 2230 (БОРЕАЛИС)
🎯 Задача: Провести RCA анализ и предложить корректирующие действия
📋 Формат: Отчет 8D с разделами: проблема, анализ причин, меры, результаты
📊 Данные: Статистика брака за месяц, температурные графики
                    """
                },
                "Закупки": {
                    "bad": "Нужен анализ поставщиков",
                    "good": """
🎭 Роль: Менеджер по закупкам с доступом к рыночным данным
🏭 Контекст: Закупка FB 2230 (БОРЕАЛИС), объем 50 т/мес, 3 поставщика
🎯 Задача: Сравнить поставщиков по цене, качеству, надежности
📋 Формат: Сравнительная таблица с весовыми коэффициентами
💰 Критерии: Цена 40%, Качество 30%, Надежность 20%, Сервис 10%
                    """
                }
            }
            
            for case_name, prompts in cases.items():
                st.markdown(f"**{case_name}**")
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("❌ Неэффективно")
                    st.code(prompts['bad'], language='text')
                with col2:
                    st.markdown("✅ Эффективно")  
                    st.code(prompts['good'], language='text')
                st.markdown("---")

        with tab4:
            st.subheader("Практическое задание")
            
            st.write("Улучшите производственный запрос:")
            
            bad_prompt = "Нужно рассчитать сколько сырья закупить"
            
            st.code(bad_prompt, language="text")
            
            improved = st.text_area(
                "Ваш улучшенный вариант:",
                height=150,
                placeholder="🎭 Роль: Менеджер по закупкам...",
                help="Используйте структуру C.R.E.A.T.E."
            )
            
            col1, col2 = st.columns([1, 1])
            with col1:
                if st.button("Проверить улучшение", type="primary"):
                    if improved and len(improved) > len(bad_prompt) + 50:
                        st.session_state.user_progress['basics_completed'] = True
                        st.session_state.efficiency_data['time_saved'] += 30
                        st.success("✅ Отлично! Такой промт сэкономит до 30 минут работы!")
                    else:
                        st.warning("⚠️ Можно добавить больше конкретики для производства")
            
            with col2:
                if st.button("Показать эталон"):
                    st.code("""
🎭 Роль: Менеджер по закупкам с доступом к производственному плану
🏭 Контекст: Производство ПП туб, план на январь 2025 - 2 млн шт
🎯 Задача: Рассчитать потребность в полипропилене FB 2230 (БОРЕАЛИС) на месяц
📋 Формат: Таблица с помесячным разбиением + график поставок
📊 Данные: Норма расхода 5г/туба, текущий остаток 8т, страховой запас 5т
⚡ Ограничения: Время поставки 7 дней, минимальная партия 10т
                    """, language="text")

    def render_sandbox_section(self):
        st.header("🏗️ Производственная Песочница")
        col1, col2 = st.columns([1, 1])

        with col1:
            st.subheader("Конструктор промта")
            department = st.selectbox(
                "Выберите направление:",
                list(self.departments.keys()),
                format_func=lambda x: f"{self.departments[x]['icon']} {x}",
                key="dept_select"
            )

            

            # Основные поля конструктора
            role = st.text_input(
                "Специализация:",
                value=st.session_state.get('role_input', "Специалист производства"),
                #value="Специалист производства",
                help="Например: 'Инженер-технолог', 'Планировщик', 'Экономист'",
                key="role_input"
            )

            context = st.text_area(
                "Производственные условия:",
                value=st.session_state.get('context_input', "Оборудование: Breyer коэкс, Материал: FB 2230 (БОРЕАЛИС)"),
                #value="Оборудование: Breyer коэкс, Материал: FB 2230 (БОРЕАЛИС)",
                help="Конкретное оборудование, материалы, параметры, смены",
                key="context_input"
            )

            task = st.text_area(
                "Что нужно сделать:",
                value=st.session_state.get('task_input', "Проанализировать и предложить решение."),
                #value="Проанализировать и предложить решение...",
                height=100,
                help="Четко сформулируйте производственную задачу",
                key="task_input"
            )

            col1a, col2a = st.columns(2)
            with col1a:
                output_format = st.selectbox(
                    "Формат вывода:",
                    ["Таблица", "Отчет", "Инструкция", "График", "Аналитическая записка", "План мероприятий"],
                    key="format_select"
                )

                tone = st.selectbox(
                    "Стиль изложения:",
                    ["Технический", "Производственный", "Аналитический", "Руководящий", "Инструктивный"],
                    key="tone_select"
                )

            with col2a:
                urgency = st.selectbox(
                    "Срочность:",
                    ["Обычная", "Повышенная", "Срочная", "Критическая"],
                    key="urgency_select"
                )

                detail_level = st.slider(
                    "Детализация:",
                    min_value=1,
                    max_value=5,
                    value=3,
                    help="1 - кратко, 5 - максимально подробно",
                    key="detail_slider"
                )

            with st.expander("📊 Дополнительные параметры"):
                include_data = st.checkbox("Включить примеры данных", value=True, key="include_data")
                include_kpi = st.checkbox("Включить расчет KPI", value=True, key="include_kpi")
                include_risks = st.checkbox("Включить анализ рисков", value=True, key="include_risks")

            if st.button("🧩 Собрать промт"):
                final_prompt = self.build_final_prompt(
                    role=role,
                    context=context,
                    task=task,
                    output_format=output_format,
                    tone=tone,
                    urgency=urgency,
                    detail=detail_level,
                    include_data=include_data,
                    include_kpi=include_kpi,
                    include_risks=include_risks
                )
                st.session_state.final_prompt = final_prompt
                st.session_state.show_preview = True
                st.session_state.user_progress['sandbox_used'] = True
                st.session_state.efficiency_data['time_saved'] += 45
                st.rerun()

        with col2:
            st.subheader("Превью ответа")
            if st.session_state.get('show_preview', False):
                st.markdown("**🧩 Собранный промт:**")
                st.code(st.session_state.final_prompt, language="text")

                prompt_name = st.text_input("Название промта:", value=f"Промт_{datetime.now().strftime('%H%M')}", key="prompt_name")

                col_save, col_use = st.columns(2)
                with col_save:
                    if st.button("💾 Сохранить промт"):
                        try:
                            self.save_prompt(prompt_name, st.session_state.final_prompt, department)
                            st.success("Промт сохранен!")
                        except Exception as e:
                            st.error(f"Ошибка при сохранении: {e}")

                with col_use:
                    if st.button("🚀 Использовать шаблон"):
                        st.info("Перейдите в Галерею шаблонов для использования")

                st.markdown("**🤖 Пример ответа ИИ:**")
                response = self.generate_sample_response(department, st.session_state.final_prompt)
                st.info(response)

                efficiency_gain = self.calculate_efficiency_gain(department, st.session_state.get('detail_slider', 3))
                st.metric("💪 Ожидаемая эффективность", f"+{efficiency_gain}%")

                col_download, col_reset = st.columns(2)
                with col_download:
                    st.download_button(
                        "📥 Скачать промт",
                        st.session_state.final_prompt,
                        file_name=f"Тубопласт_промт_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
                        key="download_prompt"
                    )
                with col_reset:
                    if st.button("🔄 Новый промт"):
                        st.session_state.show_preview = False
                        st.session_state.final_prompt = ""
                        #st.experimental_rerun()
                        st.rerun()
            else:
                st.info("👆 Соберите промт для просмотра результата")
                st.markdown(
                    "**💡 Советы для Тубопласт:**\n"
                    "1. Указывайте конкретные модели оборудования\n"
                    "2. Используйте реальные марки материалов\n"
                    "3. Задавайте измеримые задачи\n"
                    "4. Определяйте формат ответа\n"
                    "5. Учитывайте производственные ограничения"
                )

    def build_final_prompt(self, role, context, task, output_format, tone, urgency, detail, include_data, include_kpi, include_risks):
        prompt_parts = [
            f"🎭 РОЛЬ: {role} на предприятии Тубопласт-Отрадное",
            f"🏭 КОНТЕКСТ ПРОИЗВОДСТВА: {context}",
            f"🎯 ЗАДАЧА: {task}",
            f"📋 ФОРМАТ ВЫВОДА: {output_format}",
            f"🎨 СТИЛЬ: {tone}",
            f"⚡ СРОЧНОСТЬ: {urgency}",
            f"📊 ДЕТАЛИЗАЦИЯ: {detail}/5"
        ]
        if include_data:
            prompt_parts.append("📈 ДАННЫЕ: Включи реальные производственные данные и примеры")
        if include_kpi:
            prompt_parts.append("📊 KPI: Рассчитай ключевые показатели эффективности")
        if include_risks:
            prompt_parts.append("⚠️ РИСКИ: Проанализируй потенциальные риски и предложи меры по их снижению")
        prompt_parts.extend([
            "💪 ЦЕЛЬ: Предоставить практическое, готовое к использованию решение",
            "🏭 СПЕЦИФИКА: Учитывай особенности производства пластиковых туб"
        ])
        return "\n\n".join(prompt_parts)

    def generate_sample_response(self, department, task):
        """Генерация примерного ответа в зависимости от отдела"""
        responses = {
            "🏭 Планирование производства": """
**ОПТИМИЗИРОВАННЫЙ ГРАФИК ПРОИЗВОДСТВА**
Линия Breyer коэкс | Неделя с 15.12.2024

| Дата | Смена | Заказ | Материал | План, шт | Факт, шт | OEE, % |
|------|-------|-------|----------|----------|----------|--------|
| 15.12 | 1 | ТУБ-001 | ПП | 25,000 | 24,800 | 95.2 |
| 15.12 | 2 | ТУБ-002 | ПЭ | 23,000 | 22,500 | 92.8 |

**ВЫВОДЫ:** 
• Загрузка линии: 87% 
• Рекомендация: Увеличить сменность на 15%
            """,
            "💰 Расчет себестоимости и ценообразование": """
**КАЛЬКУЛЯЦИЯ СЕБЕСТОИМОСТИ**
Туба ПП 40mm | Партия 100,000 шт

| Статья затрат | Сумма, руб | Доля, % |
|---------------|------------|---------|
| Сырье ПП | 45,000 | 58.4 |
| Энергия | 12,000 | 15.6 |
| Зарплата | 8,500 | 11.0 |
| Амортизация | 6,200 | 8.1 |

**ИТОГО:** 77,100 руб (0.77 руб/шт)
**Рекомендуемая цена:** 1.15 руб/шт (маржа 33%)
            """,
            "🔍 Анализ качества и снижение брака": """
**АНАЛИЗ БРАКА 'НЕПРОПЛАВ'**
Период: Декабрь 2024 | Линия: Breyer коэкс

**ОСНОВНЫЕ ПРИЧИНЫ:**
1. Низкая температура экструзии (45%)
2. Износ формующей головки (30%) 
3. Неправильная скорость (25%)

**ПЛАН МЕРОПРИЯТИЙ:**
• Калибровка термопар (срочно)
• Замена головки (до 20.12)
• Обучение операторов
            """
        }
        
        # Определяем тип ответа по отделу
        return responses.get(department, """
**СТАНДАРТНЫЙ ОТВЕТ ИИ:**

На основе предоставленных данных будет сгенерирован структурированный ответ, включающий:
• Анализ текущей ситуации
• Расчеты и показатели
• Рекомендации по улучшению
• План мероприятий
• Ожидаемые KPI

Ответ будет адаптирован под конкретные условия Тубопласт-Отрадное.
        """)

    def calculate_efficiency_gain(self, department, detail_level):
        base_gains = {
            "🏭 Планирование производства": 40,
            "💰 Бухгалтерия": 35,
            "🔧 Предиктивное обслуживание": 50
        }
        base_gain = base_gains.get(department, 30)
        detail_multiplier = 1 + (int(detail_level) - 1) * 0.1
        return int(base_gain * detail_multiplier)

    def save_prompt(self, name, prompt, department):
        """Сохранение промта пользователя в session_state"""
        if not name:
            name = f"Промт_{datetime.now().strftime('%H%M')}"
        prompt_data = {
            "id": str(uuid.uuid4())[:8],
            "name": name,
            "prompt": prompt,
            "department": department,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "used_count": 0,
            "efficiency_score": 0
        }
        st.session_state.saved_prompts.append(prompt_data)
        st.session_state.user_progress['prompts_saved'] = st.session_state.user_progress.get('prompts_saved', 0) + 1
        st.session_state.efficiency_data['documents_processed'] = st.session_state.efficiency_data.get('documents_processed', 0) + 1

    def render_templates_section(self):
        st.header("📚 Галерея шаблонов для Тубопласт-Отрадное")
        selected_dept = st.selectbox(
            "Фильтр по направлениям:",
            ["Все направления"] + list(self.departments.keys()),
            key="template_filter"
        )
        search_query = st.text_input("🔍 Поиск по шаблонам:", placeholder="Введите ключевые слова...", key="template_search")

        if selected_dept == "Все направления":
            departments_to_show = self.departments
        else:
            departments_to_show = {selected_dept: self.departments[selected_dept]}

        template_count = 0
        for dept_name, dept_data in departments_to_show.items():
            st.markdown(f"### {dept_data['icon']} {dept_name}")
            for template in dept_data['templates']:
                if search_query and search_query.lower() not in template['title'].lower() and search_query.lower() not in template['prompt'].lower():
                    continue
                template_count += 1
                with st.expander(f"**{template['title']}** • {template.get('kpi','')}", expanded=False):
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.markdown(f"**🎭 Роль:** {template['role']}")
                        st.markdown("**📝 Шаблон промта:**")
                        st.code(template['prompt'], language="text")
                    with col2:
                        st.markdown("**💡 Пример использования:**")
                        st.info(template.get('example_input', ''))
                        st.markdown("**📈 KPI:**")
                        st.success(template.get('kpi', ''))
                        if st.button("🚀 Использовать", key=f"use_{template['title']}_{template_count}"):
                            st.session_state.user_progress['templates_viewed'] = st.session_state.user_progress.get('templates_viewed', 0) + 1
                            st.session_state.efficiency_data['tasks_completed'] = st.session_state.efficiency_data.get('tasks_completed', 0) + 1
                            # автозаполнение песочницы
                            st.session_state.role_input = template['role']
                            st.session_state.context_input = template.get('prompt', '')
                            st.info("Шаблон загружен в песочницу. Перейдите в раздел 'Песочница' для адаптации.")

        if template_count == 0:
            st.warning("Шаблоны не найдены для выбранного фильтра")
        else:
            st.success(f"Найдено шаблонов: {template_count}")
        st.markdown("---")
        st.markdown(
            """
            <div style="
                background-color: #f0f2f6;
                padding: 15px;
                border-radius: 10px;
                text-align: center;
                margin-top: 20px;
            ">
                <h4 style="margin-bottom: 10px;">🎯 Еще больше шаблонов по ссылке</h4>
                <p style="margin-bottom: 15px;">Получите доступ к расширенной библиотеке промтов и шаблонов</p>
                <a href="http://ds.buhsystem.ru:5000/ns/sharing/PioC8" 
                   target="_blank"
                   style="
                       display: inline-block;
                       background-color: #4CAF50;
                       color: white;
                       padding: 10px 20px;
                       text-decoration: none;
                       border-radius: 5px;
                       font-weight: bold;
                   ">
                    📂 Открыть библиотеку шаблонов
                </a>
            </div>
            """,
            unsafe_allow_html=True
        )

    def render_my_prompts_section(self):
        st.header("💾 Мои промты")
        saved = st.session_state.saved_prompts
        if not saved:
            st.info(
                "🎯 У вас пока нет сохраненных промтов.\n\n"
                "Чтобы создать свой первый промт:\n"
                "1. Перейдите в раздел 'Песочница'\n"
                "2. Соберите промт для вашей задачи\n"
                "3. Сохраните его для повторного использования"
            )
            return

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Всего промтов", len(saved))
        with col2:
            st.metric("Использовано", sum(p.get('used_count', 0) for p in saved))
        with col3:
            avg_score = (sum(p.get('efficiency_score', 0) for p in saved) / len(saved)) if saved else 0
            st.metric("Средняя оценка", f"{avg_score:.1f}/5")
        with col4:
            st.metric("Экономия времени", f"{len(saved) * 30} мин")

        st.markdown("---")
        for i, prompt in enumerate(list(saved)):  # list(...) to avoid mutation-during-iteration issues
            with st.expander(f"📝 {prompt['name']} • {prompt.get('department','')} • {prompt['created_at']}", expanded=False):
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.code(prompt['prompt'], language="text")
                with col2:
                    st.metric("Использован", f"{prompt.get('used_count', 0)} раз")
                    new_score = st.slider("Оценка эффективности:", 1, 5, prompt.get('efficiency_score', 0), key=f"score_{i}")
                    if new_score != prompt.get('efficiency_score', 0):
                        prompt['efficiency_score'] = new_score
                        st.success("Оценка обновлена!")
                    col_use, col_del = st.columns(2)
                    with col_use:
                        if st.button("🔄 Использовать", key=f"use_prompt_{i}"):
                            prompt['used_count'] = prompt.get('used_count', 0) + 1
                            st.session_state.final_prompt = prompt['prompt']
                            st.session_state.show_preview = True
                            st.success("Промт загружен в песочницу!")
                    with col_del:
                        if st.button("🗑️ Удалить", key=f"del_prompt_{i}"):
                            # remove by id to be robust
                            st.session_state.saved_prompts = [p for p in st.session_state.saved_prompts if p['id'] != prompt['id']]
                            #st.experimental_rerun()
                            st.rerun()

    def render_efficiency_section(self):
        st.header("📊 Эффективность использования ИИ")
        col1, col2 = st.columns([2, 1])
        with col1:
            st.subheader("📈 Динамика эффективности")
            efficiency_data = st.session_state.efficiency_data
            progress_data = st.session_state.user_progress

            metrics = {
                "⏱️ Сэкономлено времени (мин)": efficiency_data.get('time_saved', 0),
                "📄 Обработано документов": efficiency_data.get('documents_processed', 0),
                "✅ Выполнено задач": efficiency_data.get('tasks_completed', 0),
                "🚫 Предотвращено ошибок": efficiency_data.get('errors_prevented', 0),
                "💾 Сохранено промтов": progress_data.get('prompts_saved', 0),
                "📚 Изучено шаблонов": progress_data.get('templates_viewed', 0)
            }
            for metric, value in metrics.items():
                st.metric(metric, value)

            st.subheader("🎯 Прогресс обучения")
            learning_stages = {
                "Основы промтинга": progress_data.get('basics_completed', False),
                "Работа в песочнице": progress_data.get('sandbox_used', False),
                "Использование шаблонов": progress_data.get('templates_viewed', 0) > 0,
                "Создание своих промтов": progress_data.get('prompts_saved', 0) > 0
            }
            for stage, completed in learning_stages.items():
                status = "✅" if completed else "⏳"
                st.markdown(f"{status} {stage}")

        with col2:
            st.subheader("🏆 Рекомендации")
            recommendations = []
            if st.session_state.efficiency_data.get('time_saved', 0) < 60:
                recommendations.append("💡 Используйте шаблоны для частых задач - экономия до 45 мин на задачу")
            if st.session_state.user_progress.get('prompts_saved', 0) < 3:
                recommendations.append("💾 Сохраняйте успешные промты для повторного использования")
            if st.session_state.user_progress.get('templates_viewed', 0) < 5:
                recommendations.append("📚 Изучите шаблоны для вашего отдела - готовые решения")
            if not st.session_state.user_progress.get('basics_completed', False):
                recommendations.append("🎓 Пройдите основы промтинга - повысит эффективность на 50%")
            for rec in recommendations:
                st.info(rec)

            total_score = (
                (1 if st.session_state.user_progress.get('basics_completed') else 0) * 25 +
                (1 if st.session_state.user_progress.get('sandbox_used') else 0) * 25 +
                min(st.session_state.user_progress.get('templates_viewed', 0) * 5, 25) +
                min(st.session_state.user_progress.get('prompts_saved', 0) * 10, 25)
            )
            st.metric("Общая эффективность", f"{total_score}%")
            if total_score >= 75:
                st.success("🎉 Отличные результаты! Вы эффективно используете ИИ")
            elif total_score >= 50:
                st.warning("📈 Хорошие результаты! Есть возможности для роста")
            else:
                st.info("🚀 Начните с основ и шаблонов для быстрого прогресса")

    def render_analysis_section(self):
        st.header("🔍 Анализ промта для Тубопласт")
        st.markdown("Проанализируйте ваш производственный промт и получите рекомендации по улучшению.")
        user_prompt = st.text_area(
            "Введите ваш промт для анализа:",
            height=200,
            placeholder="Ты - инженер. Напиши про техническое обслуживание оборудования...",
            key="analysis_input"
        )
        col1, col2 = st.columns([1, 1])
        with col1:
            analyze_clicked = st.button("🔍 Проанализировать промт", key="analyze_btn")
        with col2:
            if st.button("🧹 Очистить", key="clear_analysis"):
                st.session_state.analysis_input = ""
                #st.experimental_rerun()
                st.rerun()

        if analyze_clicked:
            if user_prompt and user_prompt.strip():
                analysis = self.analyze_prompt(user_prompt)
                st.subheader("📊 Оценка качества промта")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Производственная специфика", analysis['specificity'], delta=analysis.get('specificity_delta'))
                with col2:
                    st.metric("Структура", analysis['structure'], delta=analysis.get('structure_delta'))
                with col3:
                    st.metric("Измеримость", analysis['measurability'], delta=analysis.get('measurability_delta'))
                with col4:
                    st.metric("Общая оценка", analysis['score'])

                st.subheader("💡 Рекомендации для Тубопласт:")
                for rec in analysis.get('recommendations', []):
                    if rec.get('type') == 'success':
                        st.success(f"✅ {rec.get('text')}")
                    elif rec.get('type') == 'warning':
                        st.warning(f"⚠️ {rec.get('text')}")
                    else:
                        st.info(f"💡 {rec.get('text')}")

                st.subheader("🚀 Улучшенная версия промта:")
                improved = self.improve_prompt(user_prompt)
                st.code(improved, language="text")

                if st.button("💾 Сохранить улучшенную версию"):
                    self.save_prompt(f"Улучшенный_{datetime.now().strftime('%H%M')}", improved, "Анализ")
                    st.success("Улучшенный промт сохранен!")
            else:
                st.error("Пожалуйста, введите промт для анализа")

    # ---------------- Analysis / improvement logic ----------------

    def analyze_prompt(self, prompt: str) -> dict:
        """Простейший анализ качества промта — возвращает структуру с рекомендациями."""
        analysis = {
            'specificity': 'Низкая',
            'specificity_delta': None,
            'structure': 'Средняя',
            'structure_delta': None,
            'measurability': 'Низкая',
            'measurability_delta': None,
            'score': '5/10',
            'recommendations': []
        }
        pl = prompt.lower()

        specificity_elements = 0
        if any(word in pl for word in ['bmb', 'экструдер', 'литье', 'breyer']):
            specificity_elements += 1
        if any(word in pl for word in ['пп', 'пэ', 'pph', 'полиэтилен', 'полипропилен']):
            specificity_elements += 1
        if any(word in pl for word in ['туб', 'тюб', 'горлышк', 'труба']):
            specificity_elements += 1
        if any(word in pl for word in ['температур', 'давлен', 'скорост', 'скорость']):
            specificity_elements += 1

        if specificity_elements >= 3:
            analysis['specificity'] = 'Высокая'
            analysis['specificity_delta'] = '+2'
            analysis['recommendations'].append({'type': 'success', 'text': 'Отлично: учтены специфические параметры производства'})
        elif specificity_elements >= 2:
            analysis['specificity'] = 'Средняя'
            analysis['specificity_delta'] = '0'
        else:
            analysis['specificity'] = 'Низкая'
            analysis['specificity_delta'] = '-2'
            analysis['recommendations'].append({'type': 'warning', 'text': 'Добавьте конкретные параметры: модели оборудования, марки материалов, техпараметры'})

        # Структура
        if len(prompt) < 80:
            analysis['structure'] = 'Низкая'
            analysis['structure_delta'] = '-2'
            analysis['recommendations'].append({'type': 'warning', 'text': 'Добавьте больше деталей и контекста для производства'})
        elif '\n' in prompt and len(prompt) > 150:
            analysis['structure'] = 'Высокая'
            analysis['structure_delta'] = '+1'
            analysis['recommendations'].append({'type': 'success', 'text': 'Хорошая структура с разделением на логические блоки'})

        # Измеримость
        if any(word in pl for word in ['рассчитай', 'проанализируй', 'оптимизируй', 'сравни', 'сколько', 'количество']):
            analysis['measurability'] = 'Высокая'
            analysis['measurability_delta'] = '+2'
            analysis['score'] = '7/10'
        else:
            analysis['measurability'] = 'Низкая'
            analysis['measurability_delta'] = '-2'
            analysis['recommendations'].append({'type': 'warning', 'text': 'Используйте глаголы действия: рассчитать, проанализировать, оптимизировать'})

        # Роль
        if 'роль' not in pl and ('ты -' not in pl and 'ты:' not in pl):
            analysis['recommendations'].append({'type': 'warning', 'text': 'Укажите роль для ИИ (например: "Ты - инженер-технолог Тубопласт")'})

        # Формат
        if any(word in pl for word in ['таблиц', 'отчет', 'график', 'формат', 'таблица']):
            analysis['recommendations'].append({'type': 'success', 'text': 'Хорошо: указан формат вывода для производственных данных'})
            analysis['score'] = '8/10'

        if analysis['specificity'] == 'Высокая' and analysis['measurability'] == 'Высокая':
            analysis['score'] = '9/10'
        elif analysis['specificity'] == 'Низкая' and analysis['measurability'] == 'Низкая':
            analysis['score'] = '4/10'

        return analysis

    def improve_prompt(self, prompt: str) -> str:
        """Генерация улучшенной версии промта (базовый шаблон улучшения)"""
        improvements = [
            "🎭 РОЛЬ: Специалист производства Тубопласт-Отрадное\n\n",
            "🏭 КОНТЕКСТ: ",
            "\n\n🎯 ЗАДАЧА: ",
            "\n\n📋 ФОРМАТ ВЫВОДА: таблица/отчет/график\n",
            "📊 KPI: укажите целевые показатели эффективности\n",
            "⚡ ОГРАНИЧЕНИЯ: учтите производственные условия и ресурсы"
        ]
        # Построим улучшенную версию аккуратно: не повторяем оригинал дважды
        improved = f"{improvements[0]}{improvements[1]}{prompt}\n\n{improvements[2]}{prompt}\n{improvements[3]}{improvements[4]}\n{improvements[5]}"
        # Добавляем подсказку о конкретике, если её нет
        if not any(word in prompt.lower() for word in ['bmb', 'экструдер', 'пп', 'пэ', 'breyer']):
            improved += "\n\n💡 ДЛЯ ТУБОПЛАСТ: укажите конкретные модели оборудования (например: Breyer коэкс) и марки материалов (например: FB 2230 (БОРЕАЛИС))."
        return improved

    # ---------------- Run ----------------

    def run(self):
        selected_section = self.render_sidebar()
        #st.image("https://via.placeholder.com/600x100/2C3E50/FFFFFF?text=ТУБОПЛАСТ-ОТРАДНОЕ", width=600)
        st.title("🤖 AI Ассистент для оптимизации производства")

        if selected_section == "🎯 Цели и KPI":
            self.render_goals_section()
        elif selected_section == "🎓 Основы промтинга":
            self.render_basics_section()
        elif selected_section == "🏗️ Песочница":
            self.render_sandbox_section()
        elif selected_section == "📚 Галерея шаблонов":
            self.render_templates_section()
        elif selected_section == "💾 Мои промты":
            self.render_my_prompts_section()
        elif selected_section == "📊 Эффективность":
            self.render_efficiency_section()
        elif selected_section == "🔍 Анализ промта":
            self.render_analysis_section()


if __name__ == "__main__":
    app = TuboplastApp()
    app.run()
