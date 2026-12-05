"""مولّد تلقائياً — مكتبة robotframework_debuglibrary لـ APL.

مكتبة DebugLibrary للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية DebugLibrary، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTFRAMEWORK_DEBUGLIBRARY_FUNCS = {
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد": "DebugLibrary.prompttoolkitcmd.BaseCmd",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_بر_لوب_تكرار": "DebugLibrary.prompttoolkitcmd.BaseCmd.pre_loop_iter",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_جلب_كمد_ناميس": "DebugLibrary.prompttoolkitcmd.BaseCmd.get_cmd_names",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_جلب_كومبليتير": "DebugLibrary.prompttoolkitcmd.BaseCmd.get_completer",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_جلب_هيلب_نص": "DebugLibrary.prompttoolkitcmd.BaseCmd.get_help_string",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_جلب_هيلبس": "DebugLibrary.prompttoolkitcmd.BaseCmd.get_helps",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_جلب_ينبوت": "DebugLibrary.prompttoolkitcmd.BaseCmd.get_input",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_دو_EOF": "DebugLibrary.prompttoolkitcmd.BaseCmd.do_EOF",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_دو_بدب": "DebugLibrary.prompttoolkitcmd.BaseCmd.do_pdb",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_دو_يكسيت": "DebugLibrary.prompttoolkitcmd.BaseCmd.do_exit",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_كمدلوب": "DebugLibrary.prompttoolkitcmd.BaseCmd.cmdloop",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_لوب_ونك": "DebugLibrary.prompttoolkitcmd.BaseCmd.loop_once",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_هيلب_هيلب": "DebugLibrary.prompttoolkitcmd.BaseCmd.help_help",
    "ديبوج_ليبراري_برومبتولكيتكمد_أساس_كمد_يمبتيلين": "DebugLibrary.prompttoolkitcmd.BaseCmd.emptyline",
    "ديبوج_ليبراري_برومبتولكيتكمد_برومبت_تولكيت_كمد": "DebugLibrary.prompttoolkitcmd.PromptToolkitCmd",
    "ديبوج_ليبراري_برومبتولكيتكمد_برومبت_تولكيت_كمد_جلب_ينبوت": "DebugLibrary.prompttoolkitcmd.PromptToolkitCmd.get_input",
    "ديبوج_ليبراري_جلوبالس_سينجليتون_كونتيكست": "DebugLibrary.globals.SingletonContext",
    "ديبوج_ليبراري_ديبوج_ليبراري": "DebugLibrary.DebugLibrary",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد": "DebugLibrary.debugcmd.DebugCmd",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_ألحق_كوماند": "DebugLibrary.debugcmd.DebugCmd.append_command",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_ألحق_يكسيت": "DebugLibrary.debugcmd.DebugCmd.append_exit",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_افتراضي": "DebugLibrary.debugcmd.DebugCmd.default",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_بر_لوب_تكرار": "DebugLibrary.debugcmd.DebugCmd.pre_loop_iter",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_بوستكمد": "DebugLibrary.debugcmd.DebugCmd.postcmd",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_جلب_برومبت_توكينس": "DebugLibrary.debugcmd.DebugCmd.get_prompt_tokens",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_جلب_كومبليتير": "DebugLibrary.debugcmd.DebugCmd.get_completer",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_التالي": "DebugLibrary.debugcmd.DebugCmd.do_next",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_د": "DebugLibrary.debugcmd.DebugCmd.do_d",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_دوكس": "DebugLibrary.debugcmd.DebugCmd.do_docs",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_س": "DebugLibrary.debugcmd.DebugCmd.do_s",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ستيب": "DebugLibrary.debugcmd.DebugCmd.do_step",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_سيلينيوم": "DebugLibrary.debugcmd.DebugCmd.do_selenium",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_قائمة": "DebugLibrary.debugcmd.DebugCmd.do_list",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ك": "DebugLibrary.debugcmd.DebugCmd.do_c",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ك_2": "DebugLibrary.debugcmd.DebugCmd.do_k",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_كونتينوي": "DebugLibrary.debugcmd.DebugCmd.do_continue",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_كيوردس": "DebugLibrary.debugcmd.DebugCmd.do_keywords",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ل": "DebugLibrary.debugcmd.DebugCmd.do_l",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ل_2": "DebugLibrary.debugcmd.DebugCmd.do_ll",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_لس": "DebugLibrary.debugcmd.DebugCmd.do_ls",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_لونجليست": "DebugLibrary.debugcmd.DebugCmd.do_longlist",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ليبس": "DebugLibrary.debugcmd.DebugCmd.do_libs",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_ن": "DebugLibrary.debugcmd.DebugCmd.do_n",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_هيلب": "DebugLibrary.debugcmd.DebugCmd.do_help",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_دو_يكسيت": "DebugLibrary.debugcmd.DebugCmd.do_exit",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_قائمة_ساورك": "DebugLibrary.debugcmd.DebugCmd.list_source",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_س": "DebugLibrary.debugcmd.DebugCmd.complete_s",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_سيلينيوم": "DebugLibrary.debugcmd.DebugCmd.complete_selenium",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_ك": "DebugLibrary.debugcmd.DebugCmd.complete_k",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_كيوردس": "DebugLibrary.debugcmd.DebugCmd.complete_keywords",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_ل": "DebugLibrary.debugcmd.DebugCmd.complete_l",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_كومبليت_ليبس": "DebugLibrary.debugcmd.DebugCmd.complete_libs",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_ونيكمد": "DebugLibrary.debugcmd.DebugCmd.onecmd",
    "ديبوج_ليبراري_ديبوجكمد_ديبوج_كمد_يمبتيلين": "DebugLibrary.debugcmd.DebugCmd.emptyline",
    "ديبوج_ليبراري_ديبوجكمد_شغّل_روبوت_كوماند": "DebugLibrary.debugcmd.run_robot_command",
    "ديبوج_ليبراري_روبوتاب_جلب_روبوت_ينستانك": "DebugLibrary.robotapp.get_robot_instance",
    "ديبوج_ليبراري_روبوتاب_ريسيت_روبوتفراميورك_استثناء": "DebugLibrary.robotapp.reset_robotframework_exception",
    "ديبوج_ليبراري_روبوتسيلينيوم_بدء_سيلينيوم_كوماندس": "DebugLibrary.robotselenium.start_selenium_commands",
    "ديبوج_ليبراري_روبوتفار_اسيجن_فاريابل": "DebugLibrary.robotvar.assign_variable",
    "ديبوج_ليبراري_روبوتكيورد_بارس_كيورد": "DebugLibrary.robotkeyword.parse_keyword",
    "ديبوج_ليبراري_روبوتكيورد_جد_كيورد": "DebugLibrary.robotkeyword.find_keyword",
    "ديبوج_ليبراري_روبوتكيورد_جلب_كيوردس": "DebugLibrary.robotkeyword.get_keywords",
    "ديبوج_ليبراري_روبوتكيورد_جلب_ليب_كيوردس": "DebugLibrary.robotkeyword.get_lib_keywords",
    "ديبوج_ليبراري_روبوتكيورد_شغّل_ديبوج_يف": "DebugLibrary.robotkeyword.run_debug_if",
    "ديبوج_ليبراري_روبوتكيورد_شغّل_كيورد": "DebugLibrary.robotkeyword.run_keyword",
    "ديبوج_ليبراري_روبوتليب_جلب_بويلتين_ليبس": "DebugLibrary.robotlib.get_builtin_libs",
    "ديبوج_ليبراري_روبوتليب_جلب_ليبس": "DebugLibrary.robotlib.get_libs",
    "ديبوج_ليبراري_روبوتليب_جلب_ليبس_قاموس": "DebugLibrary.robotlib.get_libs_dict",
    "ديبوج_ليبراري_روبوتليب_طابق_ليبس": "DebugLibrary.robotlib.match_libs",
    "ديبوج_ليبراري_روبوتليب_يمبورتيد_ليبراري_دوك_بويلدير": "DebugLibrary.robotlib.ImportedLibraryDocBuilder",
    "ديبوج_ليبراري_روبوتليب_يمبورتيد_ليبراري_دوك_بويلدير_بويلد": "DebugLibrary.robotlib.ImportedLibraryDocBuilder.build",
    "ديبوج_ليبراري_ساورسيلينيس_برينت_تيست_كاس_أسطر": "DebugLibrary.sourcelines.print_test_case_lines",
    "ديبوج_ليبراري_ساورسيلينيس_برينت_ساورك_أسطر": "DebugLibrary.sourcelines.print_source_lines",
    "ديبوج_ليبراري_ساورسيلينيس_تشيك_فيرسيون": "DebugLibrary.sourcelines.check_version",
    "ديبوج_ليبراري_ساورسيلينيس_روبوت_نيد_وبجراد": "DebugLibrary.sourcelines.RobotNeedUpgrade",
    "ديبوج_ليبراري_ستيبليستينير_جد_رونير_ستيب": "DebugLibrary.steplistener.find_runner_step",
    "ديبوج_ليبراري_ستيبليستينير_روبوت_ليبراري_ستيب_ليستينير_ميكسين": "DebugLibrary.steplistener.RobotLibraryStepListenerMixin",
    "ديبوج_ليبراري_ستيبليستينير_روبوت_ليبراري_ستيب_ليستينير_ميكسين_بدء_كيورد": "DebugLibrary.steplistener.RobotLibraryStepListenerMixin.start_keyword",
    "ديبوج_ليبراري_ستيبليستينير_ضبط_ستيب_نمط": "DebugLibrary.steplistener.set_step_mode",
    "ديبوج_ليبراري_ستيبليستينير_هل_ستيب_نمط": "DebugLibrary.steplistener.is_step_mode",
    "ديبوج_ليبراري_ستيليس_برينت_اوتبوت": "DebugLibrary.styles.print_output",
    "ديبوج_ليبراري_ستيليس_برينت_خطأ": "DebugLibrary.styles.print_error",
    "ديبوج_ليبراري_ستيليس_جلب_ديبوج_برومبت_توكينس": "DebugLibrary.styles.get_debug_prompt_tokens",
    "ديبوج_ليبراري_شيل_شيل": "DebugLibrary.shell.shell",
    "ديبوج_ليبراري_كمدكومبليتير_كمد_كومبليتير": "DebugLibrary.cmdcompleter.CmdCompleter",
    "ديبوج_ليبراري_كمدكومبليتير_كمد_كومبليتير_جلب_كومبليتيونس": "DebugLibrary.cmdcompleter.CmdCompleter.get_completions",
    "ديبوج_ليبراري_كيوردس_ديبوج_كيوردس": "DebugLibrary.keywords.DebugKeywords",
    "ديبوج_ليبراري_كيوردس_ديبوج_كيوردس_جلب_ريموت_ورل": "DebugLibrary.keywords.DebugKeywords.get_remote_url",
    "ديبوج_ليبراري_كيوردس_ديبوج_كيوردس_جلب_سيسيون_يد": "DebugLibrary.keywords.DebugKeywords.get_session_id",
    "ديبوج_ليبراري_كيوردس_ديبوج_كيوردس_جلب_ويبدريفير_ريموت": "DebugLibrary.keywords.DebugKeywords.get_webdriver_remote",
    "ديبوج_ليبراري_كيوردس_ديبوج_كيوردس_ديبوج": "DebugLibrary.keywords.DebugKeywords.debug",
    "ديبوج_ليبراري_كيوردس_ديبوج_كيوردس_ديبوج_يف": "DebugLibrary.keywords.DebugKeywords.debug_if",
    "ديبوج_ليبراري_ويبدريفير_جلب_ريموت_ورل": "DebugLibrary.webdriver.get_remote_url",
    "ديبوج_ليبراري_ويبدريفير_جلب_سيسيون_يد": "DebugLibrary.webdriver.get_session_id",
    "ديبوج_ليبراري_ويبدريفير_جلب_ويبدريفير_ريموت": "DebugLibrary.webdriver.get_webdriver_remote",
}

ROBOTFRAMEWORK_DEBUGLIBRARY_CONSTS = {
    "ديبوج_ليبراري_ديبوج_ليبراري_ROBOT_ليبراري_SCOPE": "DebugLibrary.DebugLibrary.ROBOT_LIBRARY_SCOPE",
    "ديبوج_ليبراري_ديبوج_ليبراري_ROBOT_ليبراري_فيرسيون": "DebugLibrary.DebugLibrary.ROBOT_LIBRARY_VERSION",
    "ديبوج_ليبراري_ديبوجكمد_هيستوري_PATH": "DebugLibrary.debugcmd.HISTORY_PATH",
    "ديبوج_ليبراري_ساورسيلينيس_ROBOT_فيريون_رونير_GET_STEP_لينينو": "DebugLibrary.sourcelines.ROBOT_VERION_RUNNER_GET_STEP_LINENO",
    "ديبوج_ليبراري_ستيبليستينير_روبوت_ليبراري_ستيب_ليستينير_ميكسين_ROBOT_ليستينير_API_فيرسيون": "DebugLibrary.steplistener.RobotLibraryStepListenerMixin.ROBOT_LISTENER_API_VERSION",
    "ديبوج_ليبراري_شيل_TEST_SUITE": "DebugLibrary.shell.TEST_SUITE",
    "ديبوج_ليبراري_فيرسيون": "DebugLibrary.VERSION",
    "ديبوج_ليبراري_فيرسيون_فيرسيون": "DebugLibrary.version.VERSION",
}

IMPORT_MODULES = ['DebugLibrary', 'DebugLibrary.cmdcompleter', 'DebugLibrary.debugcmd', 'DebugLibrary.globals', 'DebugLibrary.keywords', 'DebugLibrary.prompttoolkitcmd', 'DebugLibrary.robotapp', 'DebugLibrary.robotkeyword', 'DebugLibrary.robotlib', 'DebugLibrary.robotselenium', 'DebugLibrary.robotvar', 'DebugLibrary.shell', 'DebugLibrary.sourcelines', 'DebugLibrary.steplistener', 'DebugLibrary.styles', 'DebugLibrary.version', 'DebugLibrary.webdriver']
IMPORT_CHECK = r"(?<![\w.])(?:DebugLibrary)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTFRAMEWORK_DEBUGLIBRARY_HELP = [
    "# robotframework_debuglibrary - مكتبة DebugLibrary للغة APL",
]

_ROBOTFRAMEWORK_DEBUGLIBRARY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotframework_debuglibrary_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTFRAMEWORK_DEBUGLIBRARY_CONSTS:
        return ROBOTFRAMEWORK_DEBUGLIBRARY_CONSTS[word]
    if word in ROBOTFRAMEWORK_DEBUGLIBRARY_FUNCS:
        return ROBOTFRAMEWORK_DEBUGLIBRARY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTFRAMEWORK_DEBUGLIBRARY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTFRAMEWORK_DEBUGLIBRARY_TOKEN.sub(_robotframework_debuglibrary_replace, text)
