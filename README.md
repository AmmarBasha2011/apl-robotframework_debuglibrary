Last updated: 2026-12-05

# مكتبة robotframework_debuglibrary للغة APL

مكتبة DebugLibrary للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `DebugLibrary`.

## التثبيت

```
عمار مكتبة تحميل robotframework_debuglibrary
```

أو من داخل مشروعك:

```apl
استورد DebugLibrary
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `DebugLibrary`، فلازم تكون متسطبة:

```
pip install robotframework-debuglibrary
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 95، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد` | `DebugLibrary.prompttoolkitcmd.BaseCmd` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_بر_لوب_تكرار` | `DebugLibrary.prompttoolkitcmd.BaseCmd.pre_loop_iter` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_جلب_كمد_ناميس` | `DebugLibrary.prompttoolkitcmd.BaseCmd.get_cmd_names` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_جلب_كومبليتير` | `DebugLibrary.prompttoolkitcmd.BaseCmd.get_completer` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_جلب_هيلب_نص` | `DebugLibrary.prompttoolkitcmd.BaseCmd.get_help_string` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_جلب_هيلبس` | `DebugLibrary.prompttoolkitcmd.BaseCmd.get_helps` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_جلب_ينبوت` | `DebugLibrary.prompttoolkitcmd.BaseCmd.get_input` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_دو_EOF` | `DebugLibrary.prompttoolkitcmd.BaseCmd.do_EOF` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_دو_بدب` | `DebugLibrary.prompttoolkitcmd.BaseCmd.do_pdb` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_دو_يكسيت` | `DebugLibrary.prompttoolkitcmd.BaseCmd.do_exit` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_كمدلوب` | `DebugLibrary.prompttoolkitcmd.BaseCmd.cmdloop` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_لوب_ونك` | `DebugLibrary.prompttoolkitcmd.BaseCmd.loop_once` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_هيلب_هيلب` | `DebugLibrary.prompttoolkitcmd.BaseCmd.help_help` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_يمبتيلين` | `DebugLibrary.prompttoolkitcmd.BaseCmd.emptyline` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_برومبت_تولكيت_كمد` | `DebugLibrary.prompttoolkitcmd.PromptToolkitCmd` | دالة |
| `ديبوج_ليبراري_برومبتولكيتكمد_برومبت_تولكيت_كمد_جلب_ينبوت` | `DebugLibrary.prompttoolkitcmd.PromptToolkitCmd.get_input` | دالة |
| `ديبوج_ليبراري_جلوبالس_سينجليتون_كونتيكست` | `DebugLibrary.globals.SingletonContext` | دالة |
| `ديبوج_ليبراري_ديبوج_ليبراري` | `DebugLibrary.DebugLibrary` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد` | `DebugLibrary.debugcmd.DebugCmd` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_ألحق_كوماند` | `DebugLibrary.debugcmd.DebugCmd.append_command` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_ألحق_يكسيت` | `DebugLibrary.debugcmd.DebugCmd.append_exit` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_افتراضي` | `DebugLibrary.debugcmd.DebugCmd.default` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_بر_لوب_تكرار` | `DebugLibrary.debugcmd.DebugCmd.pre_loop_iter` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_بوستكمد` | `DebugLibrary.debugcmd.DebugCmd.postcmd` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_جلب_برومبت_توكينس` | `DebugLibrary.debugcmd.DebugCmd.get_prompt_tokens` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_جلب_كومبليتير` | `DebugLibrary.debugcmd.DebugCmd.get_completer` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_التالي` | `DebugLibrary.debugcmd.DebugCmd.do_next` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_د` | `DebugLibrary.debugcmd.DebugCmd.do_d` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_دوكس` | `DebugLibrary.debugcmd.DebugCmd.do_docs` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_س` | `DebugLibrary.debugcmd.DebugCmd.do_s` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ستيب` | `DebugLibrary.debugcmd.DebugCmd.do_step` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_سيلينيوم` | `DebugLibrary.debugcmd.DebugCmd.do_selenium` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_قائمة` | `DebugLibrary.debugcmd.DebugCmd.do_list` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ك` | `DebugLibrary.debugcmd.DebugCmd.do_c` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ك_2` | `DebugLibrary.debugcmd.DebugCmd.do_k` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_كونتينوي` | `DebugLibrary.debugcmd.DebugCmd.do_continue` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_كيوردس` | `DebugLibrary.debugcmd.DebugCmd.do_keywords` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ل` | `DebugLibrary.debugcmd.DebugCmd.do_l` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ل_2` | `DebugLibrary.debugcmd.DebugCmd.do_ll` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_لس` | `DebugLibrary.debugcmd.DebugCmd.do_ls` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_لونجليست` | `DebugLibrary.debugcmd.DebugCmd.do_longlist` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ليبس` | `DebugLibrary.debugcmd.DebugCmd.do_libs` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ن` | `DebugLibrary.debugcmd.DebugCmd.do_n` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_هيلب` | `DebugLibrary.debugcmd.DebugCmd.do_help` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_يكسيت` | `DebugLibrary.debugcmd.DebugCmd.do_exit` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_قائمة_ساورك` | `DebugLibrary.debugcmd.DebugCmd.list_source` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_س` | `DebugLibrary.debugcmd.DebugCmd.complete_s` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_سيلينيوم` | `DebugLibrary.debugcmd.DebugCmd.complete_selenium` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_ك` | `DebugLibrary.debugcmd.DebugCmd.complete_k` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_كيوردس` | `DebugLibrary.debugcmd.DebugCmd.complete_keywords` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_ل` | `DebugLibrary.debugcmd.DebugCmd.complete_l` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_ليبس` | `DebugLibrary.debugcmd.DebugCmd.complete_libs` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_ونيكمد` | `DebugLibrary.debugcmd.DebugCmd.onecmd` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_يمبتيلين` | `DebugLibrary.debugcmd.DebugCmd.emptyline` | دالة |
| `ديبوج_ليبراري_ديبوجكمد_شغّل_روبوت_كوماند` | `DebugLibrary.debugcmd.run_robot_command` | دالة |
| `ديبوج_ليبراري_روبوتاب_جلب_روبوت_ينستانك` | `DebugLibrary.robotapp.get_robot_instance` | دالة |
| `ديبوج_ليبراري_روبوتاب_ريسيت_روبوتفراميورك_استثناء` | `DebugLibrary.robotapp.reset_robotframework_exception` | دالة |
| `ديبوج_ليبراري_روبوتسيلينيوم_بدء_سيلينيوم_كوماندس` | `DebugLibrary.robotselenium.start_selenium_commands` | دالة |
| `ديبوج_ليبراري_روبوتفار_اسيجن_فاريابل` | `DebugLibrary.robotvar.assign_variable` | دالة |
| `ديبوج_ليبراري_روبوتكيورد_بارس_كيورد` | `DebugLibrary.robotkeyword.parse_keyword` | دالة |
| `ديبوج_ليبراري_روبوتكيورد_جد_كيورد` | `DebugLibrary.robotkeyword.find_keyword` | دالة |
| `ديبوج_ليبراري_روبوتكيورد_جلب_كيوردس` | `DebugLibrary.robotkeyword.get_keywords` | دالة |
| `ديبوج_ليبراري_روبوتكيورد_جلب_ليب_كيوردس` | `DebugLibrary.robotkeyword.get_lib_keywords` | دالة |
| `ديبوج_ليبراري_روبوتكيورد_شغّل_ديبوج_يف` | `DebugLibrary.robotkeyword.run_debug_if` | دالة |
| `ديبوج_ليبراري_روبوتكيورد_شغّل_كيورد` | `DebugLibrary.robotkeyword.run_keyword` | دالة |
| `ديبوج_ليبراري_روبوتليب_جلب_بويلتين_ليبس` | `DebugLibrary.robotlib.get_builtin_libs` | دالة |
| `ديبوج_ليبراري_روبوتليب_جلب_ليبس` | `DebugLibrary.robotlib.get_libs` | دالة |
| `ديبوج_ليبراري_روبوتليب_جلب_ليبس_قاموس` | `DebugLibrary.robotlib.get_libs_dict` | دالة |
| `ديبوج_ليبراري_روبوتليب_طابق_ليبس` | `DebugLibrary.robotlib.match_libs` | دالة |
| `ديبوج_ليبراري_روبوتليب_يمبورتيد_ليبراري_دوك_بويلدير` | `DebugLibrary.robotlib.ImportedLibraryDocBuilder` | دالة |
| `ديبوج_ليبراري_روبوتليب_يمبورتيد_ليبراري_دوك_بويلدير_بويلد` | `DebugLibrary.robotlib.ImportedLibraryDocBuilder.build` | دالة |
| `ديبوج_ليبراري_ساورسيلينيس_برينت_تيست_كاس_أسطر` | `DebugLibrary.sourcelines.print_test_case_lines` | دالة |
| `ديبوج_ليبراري_ساورسيلينيس_برينت_ساورك_أسطر` | `DebugLibrary.sourcelines.print_source_lines` | دالة |
| `ديبوج_ليبراري_ساورسيلينيس_تشيك_فيرسيون` | `DebugLibrary.sourcelines.check_version` | دالة |
| `ديبوج_ليبراري_ساورسيلينيس_روبوت_نيد_وبجراد` | `DebugLibrary.sourcelines.RobotNeedUpgrade` | دالة |
| `ديبوج_ليبراري_ستيبليستينير_جد_رونير_ستيب` | `DebugLibrary.steplistener.find_runner_step` | دالة |
| `ديبوج_ليبراري_ستيبليستينير_روبوت_ليبراري_ستيب_ليستينير_ميكسين` | `DebugLibrary.steplistener.RobotLibraryStepListenerMixin` | دالة |
| `ديبوج_ليبراري_ستيبليستينير_روبوت_ليبراري_ستيب_ليستينير_ميكسين_بدء_كيورد` | `DebugLibrary.steplistener.RobotLibraryStepListenerMixin.start_keyword` | دالة |
| `ديبوج_ليبراري_ستيبليستينير_ضبط_ستيب_نمط` | `DebugLibrary.steplistener.set_step_mode` | دالة |
| `ديبوج_ليبراري_ستيبليستينير_هل_ستيب_نمط` | `DebugLibrary.steplistener.is_step_mode` | دالة |
| `ديبوج_ليبراري_ستيليس_برينت_اوتبوت` | `DebugLibrary.styles.print_output` | دالة |
| `ديبوج_ليبراري_ستيليس_برينت_خطأ` | `DebugLibrary.styles.print_error` | دالة |
| `ديبوج_ليبراري_ستيليس_جلب_ديبوج_برومبت_توكينس` | `DebugLibrary.styles.get_debug_prompt_tokens` | دالة |
| `ديبوج_ليبراري_شيل_شيل` | `DebugLibrary.shell.shell` | دالة |
| `ديبوج_ليبراري_كمدكومبليتير_كمد_كومبليتير` | `DebugLibrary.cmdcompleter.CmdCompleter` | دالة |
| `ديبوج_ليبراري_كمدكومبليتير_كمد_كومبليتير_جلب_كومبليتيونس` | `DebugLibrary.cmdcompleter.CmdCompleter.get_completions` | دالة |
| `ديبوج_ليبراري_كيوردس_ديبوج_كيوردس` | `DebugLibrary.keywords.DebugKeywords` | دالة |
| `ديبوج_ليبراري_كيوردس_ديبوج_كيوردس_جلب_ريموت_ورل` | `DebugLibrary.keywords.DebugKeywords.get_remote_url` | دالة |
| `ديبوج_ليبراري_كيوردس_ديبوج_كيوردس_جلب_سيسيون_يد` | `DebugLibrary.keywords.DebugKeywords.get_session_id` | دالة |
| `ديبوج_ليبراري_كيوردس_ديبوج_كيوردس_جلب_ويبدريفير_ريموت` | `DebugLibrary.keywords.DebugKeywords.get_webdriver_remote` | دالة |
| `ديبوج_ليبراري_كيوردس_ديبوج_كيوردس_ديبوج` | `DebugLibrary.keywords.DebugKeywords.debug` | دالة |
| `ديبوج_ليبراري_كيوردس_ديبوج_كيوردس_ديبوج_يف` | `DebugLibrary.keywords.DebugKeywords.debug_if` | دالة |
| `ديبوج_ليبراري_ويبدريفير_جلب_ريموت_ورل` | `DebugLibrary.webdriver.get_remote_url` | دالة |
| `ديبوج_ليبراري_ويبدريفير_جلب_سيسيون_يد` | `DebugLibrary.webdriver.get_session_id` | دالة |
| `ديبوج_ليبراري_ويبدريفير_جلب_ويبدريفير_ريموت` | `DebugLibrary.webdriver.get_webdriver_remote` | دالة |
| `ديبوج_ليبراري_ديبوج_ليبراري_ROBOT_ليبراري_SCOPE` | `DebugLibrary.DebugLibrary.ROBOT_LIBRARY_SCOPE` | ثابت |
| `ديبوج_ليبراري_ديبوج_ليبراري_ROBOT_ليبراري_فيرسيون` | `DebugLibrary.DebugLibrary.ROBOT_LIBRARY_VERSION` | ثابت |
| `ديبوج_ليبراري_ديبوجكمد_هيستوري_PATH` | `DebugLibrary.debugcmd.HISTORY_PATH` | ثابت |
| `ديبوج_ليبراري_ساورسيلينيس_ROBOT_فيريون_رونير_GET_STEP_لينينو` | `DebugLibrary.sourcelines.ROBOT_VERION_RUNNER_GET_STEP_LINENO` | ثابت |
| `ديبوج_ليبراري_ستيبليستينير_روبوت_ليبراري_ستيب_ليستينير_ميكسين_ROBOT_ليستينير_API_فيرسيون` | `DebugLibrary.steplistener.RobotLibraryStepListenerMixin.ROBOT_LISTENER_API_VERSION` | ثابت |
| `ديبوج_ليبراري_شيل_TEST_SUITE` | `DebugLibrary.shell.TEST_SUITE` | ثابت |
| `ديبوج_ليبراري_فيرسيون` | `DebugLibrary.VERSION` | ثابت |
| `ديبوج_ليبراري_فيرسيون_فيرسيون` | `DebugLibrary.version.VERSION` | ثابت |
