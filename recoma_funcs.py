"""مولّد تلقائياً — مكتبة recoma لـ APL.

مكتبة recoma للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية recoma، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RECOMA_FUNCS = {
    "مكتبة_داتاسيتس_أسقط_ريدير_أسقط_ريدير": "recoma.datasets.drop_reader.DropReader",
    "مكتبة_داتاسيتس_أسقط_ريدير_أسقط_ريدير_اقرأ_يكسامبليس": "recoma.datasets.drop_reader.DropReader.read_examples",
    "مكتبة_داتاسيتس_أسقط_ريدير_فورمات_أسقط_انسوير": "recoma.datasets.drop_reader.format_drop_answer",
    "مكتبة_داتاسيتس_به_ريدير_BBH_ريدير": "recoma.datasets.bbh_reader.BBHReader",
    "مكتبة_داتاسيتس_به_ريدير_BBH_ريدير_اقرأ_يكسامبليس": "recoma.datasets.bbh_reader.BBHReader.read_examples",
    "مكتبة_داتاسيتس_جسم_8_ك_ريدير_GSM_8_K_ريدير": "recoma.datasets.gsm8k_reader.GSM8KReader",
    "مكتبة_داتاسيتس_جسم_8_ك_ريدير_GSM_8_K_ريدير_اقرأ_يكسامبليس": "recoma.datasets.gsm8k_reader.GSM8KReader.read_examples",
    "مكتبة_داتاسيتس_ريدير_QA_يكسامبل": "recoma.datasets.reader.QAExample",
    "مكتبة_داتاسيتس_ريدير_QA_يكسامبل_فيلدس": "recoma.datasets.reader.QAExample.fields",
    "مكتبة_داتاسيتس_ريدير_داتاسيت_ريدير": "recoma.datasets.reader.DatasetReader",
    "مكتبة_داتاسيتس_ريدير_داتاسيت_ريدير_اقرأ_يكسامبليس": "recoma.datasets.reader.DatasetReader.read_examples",
    "مكتبة_داتاسيتس_ريدير_داتاسيت_ريدير_جلب_يكسامبليس": "recoma.datasets.reader.DatasetReader.get_examples",
    "مكتبة_داتاسيتس_ريدير_يكسامبل": "recoma.datasets.reader.Example",
    "مكتبة_داتاسيتس_ريدير_يكسامبل_جلب_فيلد": "recoma.datasets.reader.Example.get_field",
    "مكتبة_داتاسيتس_ريدير_يكسامبل_فيلدس": "recoma.datasets.reader.Example.fields",
    "مكتبة_سيرتش_انسويرفرومستات_انسوير_فروم_حالة": "recoma.search.answerfromstate.AnswerFromState",
    "مكتبة_سيرتش_انسويرفرومستات_انسوير_فروم_حالة_جينيرات_انسوير": "recoma.search.answerfromstate.AnswerFromState.generate_answer",
    "مكتبة_سيرتش_انسويرفرومستات_ذيل_اوتبوت_انسويرير": "recoma.search.answerfromstate.TailOutputAnswerer",
    "مكتبة_سيرتش_انسويرفرومستات_ذيل_اوتبوت_انسويرير_جينيرات_انسوير": "recoma.search.answerfromstate.TailOutputAnswerer.generate_answer",
    "مكتبة_سيرتش_انسويرفرومستات_روت_انسويرير": "recoma.search.answerfromstate.RootAnswerer",
    "مكتبة_سيرتش_انسويرفرومستات_روت_انسويرير_جينيرات_انسوير": "recoma.search.answerfromstate.RootAnswerer.generate_answer",
    "مكتبة_سيرتش_حالة_سيرتش_حالة": "recoma.search.state.SearchState",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_أضف_التالي_ستيب": "recoma.search.state.SearchState.add_next_step",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_إلى_نص_تري": "recoma.search.state.SearchState.to_str_tree",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_بوستوردير_ترافيرسال": "recoma.search.state.SearchState.postorder_traversal",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_جلب_افتح_نود": "recoma.search.state.SearchState.get_open_node",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_جلب_تشيلدرين": "recoma.search.state.SearchState.get_children",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_جلب_تشيلدرين_يدس": "recoma.search.state.SearchState.get_children_ids",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_جلب_ديبث_أول_افتح_نود": "recoma.search.state.SearchState.get_depth_first_open_node",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_جلب_ديبث_الترتيب_نود": "recoma.search.state.SearchState.get_depth_nth_node",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_حدّث_سكور": "recoma.search.state.SearchState.update_score",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_حدّث_كاونتير": "recoma.search.state.SearchState.update_counter",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_كل_ينبوت_اوتبوت_برومبتس": "recoma.search.state.SearchState.all_input_output_prompts",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_كلون": "recoma.search.state.SearchState.clone",
    "مكتبة_سيرتش_حالة_سيرتش_حالة_يملك_افتح_نود": "recoma.search.state.SearchState.has_open_node",
    "مكتبة_سيرتش_حالة_سيرتش_نود": "recoma.search.state.SearchNode",
    "مكتبة_سيرتش_حالة_سيرتش_نود_أضف_ينبوت_اوتبوت_برومبت": "recoma.search.state.SearchNode.add_input_output_prompt",
    "مكتبة_سيرتش_حالة_سيرتش_نود_أغلق": "recoma.search.state.SearchNode.close",
    "مكتبة_سيرتش_حالة_سيرتش_نود_تارجيت_موديل": "recoma.search.state.SearchNode.target_model",
    "مكتبة_سيرتش_حالة_سيرتش_نود_جلب_ينبوت_اوتبوت_برومبتس": "recoma.search.state.SearchNode.get_input_output_prompts",
    "مكتبة_سيرتش_حالة_سيرتش_نود_ضبط_تاج": "recoma.search.state.SearchNode.set_tag",
    "مكتبة_سيرتش_حالة_سيرتش_نود_هل_افتح": "recoma.search.state.SearchNode.is_open",
    "مكتبة_سيرتش_سيرتش_بيست_أول_سيرتش": "recoma.search.search.BestFirstSearch",
    "مكتبة_سيرتش_سيرتش_بيست_أول_سيرتش_بريديكت": "recoma.search.search.BestFirstSearch.predict",
    "مكتبة_سيرتش_سيرتش_سيرتش_الجو": "recoma.search.search.SearchAlgo",
    "مكتبة_سيرتش_سيرتش_سيرتش_الجو_بريديكت": "recoma.search.search.SearchAlgo.predict",
    "مكتبة_سيرتش_سيرتش_سيرتش_الجو_يكسيكوت": "recoma.search.search.SearchAlgo.execute",
    "مكتبة_سيرتش_سيرتش_كلين_اسم": "recoma.search.search.clean_name",
    "مكتبة_سيرتش_سيرتش_يكسامبل_بريديكتيون": "recoma.search.search.ExamplePrediction",
    "مكتبة_سيرتش_كونترولير_كونترولير": "recoma.search.controller.Controller",
    "مكتبة_سيرتش_كونترولير_كونترولير_يكسيكوت": "recoma.search.controller.Controller.execute",
    "مكتبة_سيرتش_يرلي_ستوبينج_أقصى_سيرتش_ديبث": "recoma.search.early_stopping.MaxSearchDepth",
    "مكتبة_سيرتش_يرلي_ستوبينج_أقصى_سيرتش_ديبث_شاولد_إيقاف": "recoma.search.early_stopping.MaxSearchDepth.should_stop",
    "مكتبة_سيرتش_يرلي_ستوبينج_أقصى_سيرتش_يتيراتيونس": "recoma.search.early_stopping.MaxSearchIterations",
    "مكتبة_سيرتش_يرلي_ستوبينج_أقصى_سيرتش_يتيراتيونس_شاولد_إيقاف": "recoma.search.early_stopping.MaxSearchIterations.should_stop",
    "مكتبة_سيرتش_يرلي_ستوبينج_ماكسيموم_LLM_كالس": "recoma.search.early_stopping.MaximumLLMCalls",
    "مكتبة_سيرتش_يرلي_ستوبينج_ماكسيموم_LLM_كالس_شاولد_إيقاف": "recoma.search.early_stopping.MaximumLLMCalls.should_stop",
    "مكتبة_سيرتش_يرلي_ستوبينج_ماكسيموم_LLM_كوست": "recoma.search.early_stopping.MaximumLLMCost",
    "مكتبة_سيرتش_يرلي_ستوبينج_ماكسيموم_LLM_كوست_شاولد_إيقاف": "recoma.search.early_stopping.MaximumLLMCost.should_stop",
    "مكتبة_سيرتش_يرلي_ستوبينج_يرلي_ستوبينج_شرط": "recoma.search.early_stopping.EarlyStoppingCondition",
    "مكتبة_سيرتش_يرلي_ستوبينج_يرلي_ستوبينج_شرط_شاولد_إيقاف": "recoma.search.early_stopping.EarlyStoppingCondition.should_stop",
    "مكتبة_شغّل_ينفيرينك_بارس_ارجومينتس": "recoma.run_inference.parse_arguments",
    "مكتبة_شغّل_ينفيرينك_بويلد_جراديو_ينتيرفاك": "recoma.run_inference.build_gradio_interface",
    "مكتبة_شغّل_ينفيرينك_بويلد_كونفيجورابل_سيستيمس": "recoma.run_inference.build_configurable_systems",
    "مكتبة_شغّل_ينفيرينك_بويلد_كونفيجورابل_سيستيمس_فروم_جسون": "recoma.run_inference.build_configurable_systems_from_json",
    "مكتبة_شغّل_ينفيرينك_جراديو_ديمو_فن": "recoma.run_inference.gradio_demo_fn",
    "مكتبة_شغّل_ينفيرينك_ديمو_نمط": "recoma.run_inference.demo_mode",
    "مكتبة_شغّل_ينفيرينك_فرّغ_بريديكتيونس": "recoma.run_inference.dump_predictions",
    "مكتبة_شغّل_ينفيرينك_كونفيجورابل_سيستيمس": "recoma.run_inference.ConfigurableSystems",
    "مكتبة_شغّل_ينفيرينك_مين": "recoma.run_inference.main",
    "مكتبة_شغّل_ينفيرينك_ينفيرينك_نمط": "recoma.run_inference.inference_mode",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير": "recoma.models.core.base_react_controller.BaseReactController",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_ألحق_ميساج_إلى_هيستوري": "recoma.models.core.base_react_controller.BaseReactController.append_message_to_history",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_التالي_ستيب_اند_اكتيون_ينبوت": "recoma.models.core.base_react_controller.BaseReactController.next_step_and_action_input",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_التالي_ستيب_اند_وبسيرفاتيون_ينبوت": "recoma.models.core.base_react_controller.BaseReactController.next_step_and_observation_input",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_التالي_ستيب_اند_ينبوت": "recoma.models.core.base_react_controller.BaseReactController.next_step_and_input",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_تيرمينات_ويث_اوتبوت": "recoma.models.core.base_react_controller.BaseReactController.terminate_with_output",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_جلب_تشيلدرين": "recoma.models.core.base_react_controller.BaseReactController.get_children",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_جلب_ريكت_نود": "recoma.models.core.base_react_controller.BaseReactController.get_react_node",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_جلب_ستيب": "recoma.models.core.base_react_controller.BaseReactController.get_step",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_جلب_هيستوري": "recoma.models.core.base_react_controller.BaseReactController.get_history",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_سوماريز_هيستوري": "recoma.models.core.base_react_controller.BaseReactController.summarize_history",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_ضبط_ستيب": "recoma.models.core.base_react_controller.BaseReactController.set_step",
    "مكتبة_موديلس_كور_أساس_موديل_أساس_موديل": "recoma.models.core.base_model.BaseModel",
    "مكتبة_موديلس_كور_أساس_موديل_أساس_موديل_بويلد_جديد_ستاتيس": "recoma.models.core.base_model.BaseModel.build_new_states",
    "مكتبة_موديلس_كور_أساس_موديل_أساس_موديل_جينيرات_اوتبوت": "recoma.models.core.base_model.BaseModel.generate_output",
    "مكتبة_موديلس_كور_برومبتيد_لم_موديل_برومبتيد_LM_موديل": "recoma.models.core.prompted_lm_model.PromptedLMModel",
    "مكتبة_موديلس_كور_برومبتيد_لم_موديل_برومبتيد_LM_موديل_بوبولات_تيمبلات_ديكتيوناري": "recoma.models.core.prompted_lm_model.PromptedLMModel.populate_template_dictionary",
    "مكتبة_موديلس_كور_برومبتيد_لم_موديل_برومبتيد_LM_موديل_بويلد_لم_ينبوت": "recoma.models.core.prompted_lm_model.PromptedLMModel.build_lm_input",
    "مكتبة_موديلس_كور_برومبتيد_لم_موديل_برومبتيد_LM_موديل_جينيرات_اوتبوت": "recoma.models.core.prompted_lm_model.PromptedLMModel.generate_output",
    "مكتبة_موديلس_كور_جينيراتور_LM_جينيراتور": "recoma.models.core.generator.LMGenerator",
    "مكتبة_موديلس_كور_جينيراتور_LM_جينيراتور_جينيرات": "recoma.models.core.generator.LMGenerator.generate",
    "مكتبة_موديلس_كور_جينيراتور_LM_جينيراتور_جينيراتور_بارامس_إلى_ارجس": "recoma.models.core.generator.LMGenerator.generator_params_to_args",
    "مكتبة_موديلس_كور_جينيراتور_LM_جينيراتور_يكستراكت_رول_ميساجيس": "recoma.models.core.generator.LMGenerator.extract_role_messages",
    "مكتبة_موديلس_كور_جينيراتور_جينيراتور_بارامس": "recoma.models.core.generator.GeneratorParams",
    "مكتبة_موديلس_كور_جينيراتور_جينيراتيون_اوتبوتس": "recoma.models.core.generator.GenerationOutputs",
    "مكتبة_موديلس_كور_وتيليتي_موديلس_راوتير_موديل": "recoma.models.core.utility_models.RouterModel",
    "مكتبة_موديلس_كور_وتيليتي_موديلس_ريجيكس_يكستراكتور": "recoma.models.core.utility_models.RegexExtractor",
    "مكتبة_موديلس_كور_وتيليتي_موديلس_ريجيكس_يكستراكتور_جينيرات_اوتبوت": "recoma.models.core.utility_models.RegexExtractor.generate_output",
    "مكتبة_موديلس_يمبل_ديكومب_كونترولير_ديكومب_كونترولير": "recoma.models.impl.decomp_controller.DecompController",
    "مكتبة_موديلس_يمبل_ديكومب_كونترولير_ديكومب_كونترولير_بويلد_فار_اسيجنمينتس": "recoma.models.impl.decomp_controller.DecompController.build_var_assignments",
    "مكتبة_موديلس_يمبل_ديكومب_كونترولير_ديكومب_كونترولير_حدّث_كويستيون_ويث_فارس": "recoma.models.impl.decomp_controller.DecompController.update_question_with_vars",
    "مكتبة_موديلس_يمبل_ريكت_كونترولير_سيمبل_ريكت_كونترولير": "recoma.models.impl.react_controller.SimpleReactController",
    "مكتبة_موديلس_يمبل_ريكت_كونترولير_سيمبل_ريكت_كونترولير_ألحق_ميساج_إلى_هيستوري": "recoma.models.impl.react_controller.SimpleReactController.append_message_to_history",
    "مكتبة_موديلس_يمبل_ريكت_كونترولير_سيمبل_ريكت_كونترولير_التالي_ستيب_اند_اكتيون_ينبوت": "recoma.models.impl.react_controller.SimpleReactController.next_step_and_action_input",
    "مكتبة_موديلس_يمبل_ريكت_كونترولير_سيمبل_ريكت_كونترولير_التالي_ستيب_اند_وبسيرفاتيون_ينبوت": "recoma.models.impl.react_controller.SimpleReactController.next_step_and_observation_input",
    "مكتبة_موديلس_يمبل_ريكت_كونترولير_سيمبل_ريكت_كونترولير_بويلد_ميساج_ثريد": "recoma.models.impl.react_controller.SimpleReactController.build_message_thread",
    "مكتبة_موديلس_يمبل_ريكت_كونترولير_سيمبل_ريكت_كونترولير_تيرمينات_ويث_اوتبوت": "recoma.models.impl.react_controller.SimpleReactController.terminate_with_output",
    "مكتبة_موديلس_يمبل_ريكت_كونترولير_سيمبل_ريكت_كونترولير_سوماريز_هيستوري": "recoma.models.impl.react_controller.SimpleReactController.summarize_history",
    "مكتبة_موديلس_يمبل_ريكت_كونترولير_ميساج": "recoma.models.impl.react_controller.Message",
    "مكتبة_موديلس_يمبل_ل_2_م_كونترولير_ليست_إلى_موست_كونترولير": "recoma.models.impl.l2m_controller.LeastToMostController",
    "مكتبة_موديلس_يمبل_ل_2_م_كونترولير_ليست_إلى_موست_كونترولير_بارس_ديكومبوسيتيون": "recoma.models.impl.l2m_controller.LeastToMostController.parse_decomposition",
    "مكتبة_موديلس_يمبل_ليت_لم_جينيراتور_ليت_LLM_جينيراتور": "recoma.models.impl.lite_llm_generator.LiteLLMGenerator",
    "مكتبة_موديلس_يمبل_ليت_لم_جينيراتور_ليت_LLM_جينيراتور_جينيرات": "recoma.models.impl.lite_llm_generator.LiteLLMGenerator.generate",
    "مكتبة_موديلس_يمبل_ليت_لم_جينيراتور_ليت_LLM_جينيراتور_كومبليتيون_ويث_باكوف": "recoma.models.impl.lite_llm_generator.LiteLLMGenerator.completion_with_backoff",
    "مكتبة_موديلس_يمبل_ليت_لم_جينيراتور_مخزّن_ليتيلم_استدعاء": "recoma.models.impl.lite_llm_generator.cached_litellm_call",
    "مكتبة_موديلس_يمبل_ماث_يكسيكوتير_سولف_يت": "recoma.models.impl.math_executer.solve_it",
    "مكتبة_موديلس_يمبل_ماث_يكسيكوتير_لكم": "recoma.models.impl.math_executer.lcm",
    "مكتبة_موديلس_يمبل_ماث_يكسيكوتير_ماث_بروجرام_يكسيكوتير": "recoma.models.impl.math_executer.MathProgramExecuter",
    "مكتبة_موديلس_يمبل_ماث_يكسيكوتير_ماث_بروجرام_يكسيكوتير_جينيرات_اوتبوت": "recoma.models.impl.math_executer.MathProgramExecuter.generate_output",
    "مكتبة_موديلس_يمبل_ماث_يكسيكوتير_ماث_بروجرام_يكسيكوتير_يفال_بروجرام": "recoma.models.impl.math_executer.MathProgramExecuter.eval_program",
    "مكتبة_موديلس_يمبل_وبيني_جينيراتورس_افتح_AI_تشات_جينيراتور": "recoma.models.impl.openai_generators.OpenAIChatGenerator",
    "مكتبة_موديلس_يمبل_وبيني_جينيراتورس_افتح_AI_تشات_جينيراتور_جينيرات": "recoma.models.impl.openai_generators.OpenAIChatGenerator.generate",
    "مكتبة_موديلس_يمبل_وبيني_جينيراتورس_افتح_AI_تشات_جينيراتور_كومبليتيون_ويث_باكوف": "recoma.models.impl.openai_generators.OpenAIChatGenerator.completion_with_backoff",
    "مكتبة_موديلس_يمبل_وبيني_جينيراتورس_مخزّن_وبيني_تشات_استدعاء": "recoma.models.impl.openai_generators.cached_openai_chat_call",
}

RECOMA_CONSTS = {
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_STEP_TYPES": "recoma.models.core.base_react_controller.BaseReactController.STEP_TYPES",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_اكتيون": "recoma.models.core.base_react_controller.BaseReactController.ACTION",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_ثاوغت": "recoma.models.core.base_react_controller.BaseReactController.THOUGHT",
    "مكتبة_موديلس_كور_أساس_ريكت_كونترولير_أساس_ريكت_كونترولير_وبسيرفاتيون": "recoma.models.core.base_react_controller.BaseReactController.OBSERVATION",
}

IMPORT_MODULES = ['recoma', 'recoma.datasets.bbh_reader', 'recoma.datasets.drop_reader', 'recoma.datasets.gsm8k_reader', 'recoma.datasets.reader', 'recoma.models.core.base_model', 'recoma.models.core.base_react_controller', 'recoma.models.core.generator', 'recoma.models.core.prompted_lm_model', 'recoma.models.core.utility_models', 'recoma.models.impl.decomp_controller', 'recoma.models.impl.l2m_controller', 'recoma.models.impl.lite_llm_generator', 'recoma.models.impl.math_executer', 'recoma.models.impl.openai_generators', 'recoma.models.impl.react_controller', 'recoma.run_inference', 'recoma.search.answerfromstate', 'recoma.search.controller', 'recoma.search.early_stopping', 'recoma.search.search', 'recoma.search.state']
IMPORT_CHECK = r"(?<![\w.])(?:recoma)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RECOMA_HELP = [
    "# recoma - مكتبة recoma للغة APL",
]

_RECOMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _recoma_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RECOMA_CONSTS:
        return RECOMA_CONSTS[word]
    if word in RECOMA_FUNCS:
        return RECOMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RECOMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RECOMA_TOKEN.sub(_recoma_replace, text)
