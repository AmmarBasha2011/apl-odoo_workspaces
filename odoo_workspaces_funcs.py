"""مولّد تلقائياً — مكتبة odoo_workspaces لـ APL.

مكتبة ow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ODOO_WORKSPACES_FUNCS = {
    "و_اسكباس_مين": "ow.askpass.main",
    "و_توي_جلوبال_إعداد_أضف_ريموت_ريكويست": "ow.tui.global_config.AddRemoteRequest",
    "و_توي_جلوبال_إعداد_أضف_ريموت_سكرين": "ow.tui.global_config.AddRemoteScreen",
    "و_توي_جلوبال_إعداد_أضف_ريموت_سكرين_عند_بوتون_بريسيد": "ow.tui.global_config.AddRemoteScreen.on_button_pressed",
    "و_توي_جلوبال_إعداد_أضف_ريموت_سكرين_عند_ينبوت_سوبميتيد": "ow.tui.global_config.AddRemoteScreen.on_input_submitted",
    "و_توي_جلوبال_إعداد_أضف_ريموت_سكرين_كومبوس": "ow.tui.global_config.AddRemoteScreen.compose",
    "و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين": "ow.tui.global_config.GlobalConfigScreen",
    "و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_اكتيون_ساف": "ow.tui.global_config.GlobalConfigScreen.action_save",
    "و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_عند_بوتون_بريسيد": "ow.tui.global_config.GlobalConfigScreen.on_button_pressed",
    "و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_عند_خيار_قائمة_خيار_هيغليغتيد": "ow.tui.global_config.GlobalConfigScreen.on_option_list_option_highlighted",
    "و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_عند_ماونت": "ow.tui.global_config.GlobalConfigScreen.on_mount",
    "و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_كومبوس": "ow.tui.global_config.GlobalConfigScreen.compose",
    "و_توي_داشبورد_داشبورد_اب": "ow.tui.dashboard.DashboardApp",
    "و_توي_داشبورد_داشبورد_اب_اكتيون_كانسيل": "ow.tui.dashboard.DashboardApp.action_cancel",
    "و_توي_داشبورد_داشبورد_اب_عند_كوماند_باليت_خيار_هيغليغتيد": "ow.tui.dashboard.DashboardApp.on_command_palette_option_highlighted",
    "و_توي_داشبورد_داشبورد_اب_عند_كوماند_باليت_كلوسيد": "ow.tui.dashboard.DashboardApp.on_command_palette_closed",
    "و_توي_داشبورد_داشبورد_اب_عند_ماونت": "ow.tui.dashboard.DashboardApp.on_mount",
    "و_توي_داشبورد_داشبورد_اب_واتش_ثيم": "ow.tui.dashboard.DashboardApp.watch_theme",
    "و_توي_داشبورد_شغّل_داشبورد": "ow.tui.dashboard.run_dashboard",
    "و_توي_داشبورد_مين_سكرين": "ow.tui.dashboard.MainScreen",
    "و_توي_داشبورد_مين_سكرين_اكتيون_ابلي": "ow.tui.dashboard.MainScreen.action_apply",
    "و_توي_داشبورد_مين_سكرين_اكتيون_احذف": "ow.tui.dashboard.MainScreen.action_remove",
    "و_توي_داشبورد_مين_سكرين_اكتيون_ارتشيف_توجل": "ow.tui.dashboard.MainScreen.action_archive_toggle",
    "و_توي_داشبورد_مين_سكرين_اكتيون_افتح_يديتور": "ow.tui.dashboard.MainScreen.action_open_editor",
    "و_توي_داشبورد_مين_سكرين_اكتيون_امسح_سجل": "ow.tui.dashboard.MainScreen.action_clear_log",
    "و_توي_داشبورد_مين_سكرين_اكتيون_برون": "ow.tui.dashboard.MainScreen.action_prune",
    "و_توي_داشبورد_مين_سكرين_اكتيون_بول": "ow.tui.dashboard.MainScreen.action_pull",
    "و_توي_داشبورد_مين_سكرين_اكتيون_جديد_وركسباك": "ow.tui.dashboard.MainScreen.action_new_workspace",
    "و_توي_داشبورد_مين_سكرين_اكتيون_ريباس": "ow.tui.dashboard.MainScreen.action_rebase",
    "و_توي_داشبورد_مين_سكرين_اكتيون_ريسيت": "ow.tui.dashboard.MainScreen.action_reset",
    "و_توي_داشبورد_مين_سكرين_اكتيون_ريكويست_كويت": "ow.tui.dashboard.MainScreen.action_request_quit",
    "و_توي_داشبورد_مين_سكرين_اكتيون_ريلود_وركسباسيس": "ow.tui.dashboard.MainScreen.action_reload_workspaces",
    "و_توي_داشبورد_مين_سكرين_اكتيون_ستاتوس_لوكال": "ow.tui.dashboard.MainScreen.action_status_local",
    "و_توي_داشبورد_مين_سكرين_اكتيون_سويتش": "ow.tui.dashboard.MainScreen.action_switch",
    "و_توي_داشبورد_مين_سكرين_اكتيون_فوكوس_التالي_بان": "ow.tui.dashboard.MainScreen.action_focus_next_pane",
    "و_توي_داشبورد_مين_سكرين_اكتيون_فوكوس_بريفياوس_بان": "ow.tui.dashboard.MainScreen.action_focus_previous_pane",
    "و_توي_داشبورد_مين_سكرين_اكتيون_فوكوس_ديتيل": "ow.tui.dashboard.MainScreen.action_focus_detail",
    "و_توي_داشبورد_مين_سكرين_اكتيون_فيتش_ستاتوس": "ow.tui.dashboard.MainScreen.action_fetch_status",
    "و_توي_داشبورد_مين_سكرين_اكتيون_كورسور_دون": "ow.tui.dashboard.MainScreen.action_cursor_down",
    "و_توي_داشبورد_مين_سكرين_اكتيون_كورسور_وب": "ow.tui.dashboard.MainScreen.action_cursor_up",
    "و_توي_داشبورد_مين_سكرين_اكتيون_موف": "ow.tui.dashboard.MainScreen.action_move",
    "و_توي_داشبورد_مين_سكرين_اكتيون_هيلب": "ow.tui.dashboard.MainScreen.action_help",
    "و_توي_داشبورد_مين_سكرين_اكتيون_يديت_إعداد": "ow.tui.dashboard.MainScreen.action_edit_config",
    "و_توي_داشبورد_مين_سكرين_اكتيون_يديت_جلوبال_إعداد": "ow.tui.dashboard.MainScreen.action_edit_global_config",
    "و_توي_داشبورد_مين_سكرين_ريفريش_ستاتوس": "ow.tui.dashboard.MainScreen.refresh_status",
    "و_توي_داشبورد_مين_سكرين_ريلود_وركسباسيس": "ow.tui.dashboard.MainScreen.reload_workspaces",
    "و_توي_داشبورد_مين_سكرين_شغّل_وبيراتيون": "ow.tui.dashboard.MainScreen.run_operation",
    "و_توي_داشبورد_مين_سكرين_عند_خيار_قائمة_خيار_هيغليغتيد": "ow.tui.dashboard.MainScreen.on_option_list_option_highlighted",
    "و_توي_داشبورد_مين_سكرين_عند_ريسيز": "ow.tui.dashboard.MainScreen.on_resize",
    "و_توي_داشبورد_مين_سكرين_عند_ماونت": "ow.tui.dashboard.MainScreen.on_mount",
    "و_توي_داشبورد_مين_سكرين_كومبوس": "ow.tui.dashboard.MainScreen.compose",
    "و_توي_داشبورد_هيلب_سكرين": "ow.tui.dashboard.HelpScreen",
    "و_توي_داشبورد_هيلب_سكرين_عند_بوتون_بريسيد": "ow.tui.dashboard.HelpScreen.on_button_pressed",
    "و_توي_داشبورد_هيلب_سكرين_عند_مفتاح": "ow.tui.dashboard.HelpScreen.on_key",
    "و_توي_داشبورد_هيلب_سكرين_كومبوس": "ow.tui.dashboard.HelpScreen.compose",
    "و_توي_داشبورد_وركسباك_ينتري": "ow.tui.dashboard.WorkspaceEntry",
    "و_توي_رونير_توي_سينك": "ow.tui.runner.TuiSink",
    "و_توي_وركسباك_فورمس_برومبت_سكرين": "ow.tui.workspace_forms.PromptScreen",
    "و_توي_وركسباك_فورمس_برومبت_سكرين_عند_بوتون_بريسيد": "ow.tui.workspace_forms.PromptScreen.on_button_pressed",
    "و_توي_وركسباك_فورمس_برومبت_سكرين_عند_ينبوت_سوبميتيد": "ow.tui.workspace_forms.PromptScreen.on_input_submitted",
    "و_توي_وركسباك_فورمس_برومبت_سكرين_كومبوس": "ow.tui.workspace_forms.PromptScreen.compose",
    "و_توي_وركسباك_فورمس_جديد_وركسباك_ريكويست": "ow.tui.workspace_forms.NewWorkspaceRequest",
    "و_توي_وركسباك_فورمس_جديد_وركسباك_سكرين": "ow.tui.workspace_forms.NewWorkspaceScreen",
    "و_توي_وركسباك_فورمس_جديد_وركسباك_سكرين_عند_بوتون_بريسيد": "ow.tui.workspace_forms.NewWorkspaceScreen.on_button_pressed",
    "و_توي_وركسباك_فورمس_جديد_وركسباك_سكرين_عند_ينبوت_سوبميتيد": "ow.tui.workspace_forms.NewWorkspaceScreen.on_input_submitted",
    "و_توي_وركسباك_فورمس_جديد_وركسباك_سكرين_كومبوس": "ow.tui.workspace_forms.NewWorkspaceScreen.compose",
    "و_توي_وركسباك_فورمس_سويتش_ريكويست": "ow.tui.workspace_forms.SwitchRequest",
    "و_توي_وركسباك_فورمس_سويتش_سكرين": "ow.tui.workspace_forms.SwitchScreen",
    "و_توي_وركسباك_فورمس_سويتش_سكرين_عند_بوتون_بريسيد": "ow.tui.workspace_forms.SwitchScreen.on_button_pressed",
    "و_توي_وركسباك_فورمس_سويتش_سكرين_عند_ينبوت_سوبميتيد": "ow.tui.workspace_forms.SwitchScreen.on_input_submitted",
    "و_توي_وركسباك_فورمس_سويتش_سكرين_كومبوس": "ow.tui.workspace_forms.SwitchScreen.compose",
    "و_توي_وركسباك_فورمس_فارس_يديتور": "ow.tui.workspace_forms.VarsEditor",
    "و_توي_وركسباك_فورمس_فارس_يديتور_اكتيون_يديت_سيل": "ow.tui.workspace_forms.VarsEditor.action_edit_cell",
    "و_توي_وركسباك_فورمس_فارس_يديتور_جلب_فارس": "ow.tui.workspace_forms.VarsEditor.get_vars",
    "و_توي_وركسباك_فورمس_فارس_يديتور_عند_بوتون_بريسيد": "ow.tui.workspace_forms.VarsEditor.on_button_pressed",
    "و_توي_وركسباك_فورمس_فارس_يديتور_كومبوس": "ow.tui.workspace_forms.VarsEditor.compose",
    "و_توي_وركسباك_فورمس_وركسباك_إعداد_سكرين": "ow.tui.workspace_forms.WorkspaceConfigScreen",
    "و_توي_وركسباك_فورمس_وركسباك_إعداد_سكرين_عند_بوتون_بريسيد": "ow.tui.workspace_forms.WorkspaceConfigScreen.on_button_pressed",
    "و_توي_وركسباك_فورمس_وركسباك_إعداد_سكرين_عند_ينبوت_سوبميتيد": "ow.tui.workspace_forms.WorkspaceConfigScreen.on_input_submitted",
    "و_توي_وركسباك_فورمس_وركسباك_إعداد_سكرين_كومبوس": "ow.tui.workspace_forms.WorkspaceConfigScreen.compose",
    "و_توي_ويدجيتس_سانيتيز_يد": "ow.tui.widgets.sanitize_id",
    "و_توي_ويدجيتس_فريد_سلوجس": "ow.tui.widgets.unique_slugs",
    "و_توي_ويدجيتس_كونفيرم_ديالوج": "ow.tui.widgets.ConfirmDialog",
    "و_توي_ويدجيتس_كونفيرم_ديالوج_عند_بوتون_بريسيد": "ow.tui.widgets.ConfirmDialog.on_button_pressed",
    "و_توي_ويدجيتس_كونفيرم_ديالوج_كومبوس": "ow.tui.widgets.ConfirmDialog.compose",
    "و_توي_ويدجيتس_لابيليد_ينبوت": "ow.tui.widgets.LabeledInput",
    "و_توي_ويدجيتس_لابيليد_ينبوت_ضبط_خطأ": "ow.tui.widgets.LabeledInput.set_error",
    "و_توي_ويدجيتس_لابيليد_ينبوت_ضبط_ينابليد": "ow.tui.widgets.LabeledInput.set_enabled",
    "و_توي_ويدجيتس_لابيليد_ينبوت_عند_ماونت": "ow.tui.widgets.LabeledInput.on_mount",
    "و_توي_ويدجيتس_لابيليد_ينبوت_كومبوس": "ow.tui.widgets.LabeledInput.compose",
    "و_توي_ويدجيتس_وبيراتيون_سجل": "ow.tui.widgets.OperationLog",
    "و_توي_ويدجيتس_وبيراتيون_سجل_اكتيون_سكرول_دون": "ow.tui.widgets.OperationLog.action_scroll_down",
    "و_توي_ويدجيتس_وبيراتيون_سجل_اكتيون_سكرول_نهاية": "ow.tui.widgets.OperationLog.action_scroll_end",
    "و_توي_ويدجيتس_وبيراتيون_سجل_اكتيون_سكرول_هوم": "ow.tui.widgets.OperationLog.action_scroll_home",
    "و_توي_ويدجيتس_وبيراتيون_سجل_اكتيون_سكرول_وب": "ow.tui.widgets.OperationLog.action_scroll_up",
    "و_توي_ويدجيتس_وركسباك_ديتيل": "ow.tui.widgets.WorkspaceDetail",
    "و_توي_ويدجيتس_وركسباك_ديتيل_شو_إعداد_فقط": "ow.tui.widgets.WorkspaceDetail.show_config_only",
    "و_توي_ويدجيتس_وركسباك_ديتيل_شو_ستاتوس": "ow.tui.widgets.WorkspaceDetail.show_status",
    "و_كوماندس_ابلي_كمد_ابلي": "ow.commands.apply.cmd_apply",
    "و_كوماندس_ارتشيف_ارتشيفيد_وركسباسيس": "ow.commands.archive.archived_workspaces",
    "و_كوماندس_ارتشيف_كمد_ارتشيف": "ow.commands.archive.cmd_archive",
    "و_كوماندس_ارتشيف_كمد_ونارتشيف": "ow.commands.archive.cmd_unarchive",
    "و_كوماندس_ارتشيف_يكسيكوت_ارتشيف": "ow.commands.archive.execute_archive",
    "و_كوماندس_ارتشيف_يكسيكوت_ونارتشيف": "ow.commands.archive.execute_unarchive",
    "و_كوماندس_افتح_كمد_افتح": "ow.commands.open.cmd_open",
    "و_كوماندس_برون_كمد_برون": "ow.commands.prune.cmd_prune",
    "و_كوماندس_بول_جاثير_بول_فاكتس": "ow.commands.pull.gather_pull_facts",
    "و_كوماندس_بول_كمد_بول": "ow.commands.pull.cmd_pull",
    "و_كوماندس_تيمبلاتيس_كمد_تيمبلاتيس": "ow.commands.templates.cmd_templates",
    "و_كوماندس_رم_ريبو_ريموفال": "ow.commands.rm.RepoRemoval",
    "و_كوماندس_رم_سورفي_ريموفال": "ow.commands.rm.survey_removal",
    "و_كوماندس_رم_كمد_رم": "ow.commands.rm.cmd_rm",
    "و_كوماندس_رم_يكسيكوت_ريموفال": "ow.commands.rm.execute_removal",
    "و_كوماندس_ريباس_جاثير_فاكتس": "ow.commands.rebase.gather_facts",
    "و_كوماندس_ريباس_كمد_ريباس": "ow.commands.rebase.cmd_rebase",
    "و_كوماندس_ريسيت_جاثير_ريسيت_فاكتس": "ow.commands.reset.gather_reset_facts",
    "و_كوماندس_ريسيت_كمد_ريسيت": "ow.commands.reset.cmd_reset",
    "و_كوماندس_ستاتوس_كمد_ستاتوس": "ow.commands.status.cmd_status",
    "و_كوماندس_سويتش_جاثير_سويتش_فاكتس": "ow.commands.switch.gather_switch_facts",
    "و_كوماندس_سويتش_كمد_سويتش": "ow.commands.switch.cmd_switch",
    "و_كوماندس_شيل_ينيت_كمد_شيل_ينيت": "ow.commands.shell_init.cmd_shell_init",
    "و_كوماندس_فيتش_كمد_فيتش": "ow.commands.fetch.cmd_fetch",
    "و_كوماندس_كد_كمد_كد": "ow.commands.cd.cmd_cd",
    "و_كوماندس_لس_كمد_لس": "ow.commands.ls.cmd_ls",
    "و_كوماندس_مف_ريسولف_ديست": "ow.commands.mv.resolve_dest",
    "و_كوماندس_مف_كمد_مف": "ow.commands.mv.cmd_mv",
    "و_كوماندس_مف_يكسيكوت_موف": "ow.commands.mv.execute_move",
    "و_كوماندس_ينيت_كمد_ينيت": "ow.commands.init.cmd_init",
}

ODOO_WORKSPACES_CONSTS = {
    "و_توي_جلوبال_إعداد_أضف_ريموت_سكرين_افتراضي_CSS": "ow.tui.global_config.AddRemoteScreen.DEFAULT_CSS",
    "و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_افتراضي_CSS": "ow.tui.global_config.GlobalConfigScreen.DEFAULT_CSS",
    "و_توي_داشبورد_داشبورد_اب_TITLE": "ow.tui.dashboard.DashboardApp.TITLE",
    "و_توي_داشبورد_داشبورد_اب_افتراضي_CSS": "ow.tui.dashboard.DashboardApp.DEFAULT_CSS",
    "و_توي_داشبورد_مين_سكرين_CSS": "ow.tui.dashboard.MainScreen.CSS",
    "و_توي_داشبورد_هيلب_سكرين_افتراضي_CSS": "ow.tui.dashboard.HelpScreen.DEFAULT_CSS",
    "و_توي_رونير_TYPE_تشيكينج": "ow.tui.runner.TYPE_CHECKING",
    "و_توي_وركسباك_فورمس_برومبت_سكرين_افتراضي_CSS": "ow.tui.workspace_forms.PromptScreen.DEFAULT_CSS",
    "و_توي_وركسباك_فورمس_جديد_وركسباك_سكرين_افتراضي_CSS": "ow.tui.workspace_forms.NewWorkspaceScreen.DEFAULT_CSS",
    "و_توي_وركسباك_فورمس_سويتش_سكرين_افتراضي_CSS": "ow.tui.workspace_forms.SwitchScreen.DEFAULT_CSS",
    "و_توي_وركسباك_فورمس_فارس_يديتور_افتراضي_CSS": "ow.tui.workspace_forms.VarsEditor.DEFAULT_CSS",
    "و_توي_وركسباك_فورمس_وركسباك_إعداد_سكرين_افتراضي_CSS": "ow.tui.workspace_forms.WorkspaceConfigScreen.DEFAULT_CSS",
    "و_توي_ويدجيتس_كونفيرم_ديالوج_AUTO_FOCUS": "ow.tui.widgets.ConfirmDialog.AUTO_FOCUS",
    "و_توي_ويدجيتس_كونفيرم_ديالوج_افتراضي_CSS": "ow.tui.widgets.ConfirmDialog.DEFAULT_CSS",
    "و_توي_ويدجيتس_لابيليد_ينبوت_افتراضي_CSS": "ow.tui.widgets.LabeledInput.DEFAULT_CSS",
    "و_توي_ويدجيتس_وبيراتيون_سجل_افتراضي_CSS": "ow.tui.widgets.OperationLog.DEFAULT_CSS",
    "و_توي_ويدجيتس_وركسباك_ديتيل_افتراضي_CSS": "ow.tui.widgets.WorkspaceDetail.DEFAULT_CSS",
    "و_كوماندس_تيمبلاتيس_اوتداتيد": "ow.commands.templates.OUTDATED",
}

IMPORT_MODULES = ['ow', 'ow.askpass', 'ow.commands.apply', 'ow.commands.archive', 'ow.commands.cd', 'ow.commands.fetch', 'ow.commands.init', 'ow.commands.ls', 'ow.commands.mv', 'ow.commands.open', 'ow.commands.prune', 'ow.commands.pull', 'ow.commands.rebase', 'ow.commands.reset', 'ow.commands.rm', 'ow.commands.shell_init', 'ow.commands.status', 'ow.commands.switch', 'ow.commands.templates', 'ow.tui.dashboard', 'ow.tui.global_config', 'ow.tui.runner', 'ow.tui.widgets', 'ow.tui.workspace_forms']
IMPORT_CHECK = r"(?<![\w.])(?:ow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ODOO_WORKSPACES_HELP = [
    "# odoo_workspaces - مكتبة ow للغة APL",
]

_ODOO_WORKSPACES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _odoo_workspaces_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ODOO_WORKSPACES_CONSTS:
        return ODOO_WORKSPACES_CONSTS[word]
    if word in ODOO_WORKSPACES_FUNCS:
        return ODOO_WORKSPACES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ODOO_WORKSPACES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ODOO_WORKSPACES_TOKEN.sub(_odoo_workspaces_replace, text)
