# مكتبة odoo_workspaces للغة APL

مكتبة ow للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ow`.

## التثبيت

```
عمار مكتبة تحميل odoo_workspaces
```

أو من داخل مشروعك:

```apl
استورد ow
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ow`، فلازم تكون متسطبة:

```
pip install odoo-workspaces
```

## الكلمات اللي بتضيفها

**146 عنصراً عربياً** (الدوال: 128، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `و_اسكباس_مين` | `ow.askpass.main` | دالة |
| `و_توي_جلوبال_إعداد_أضف_ريموت_ريكويست` | `ow.tui.global_config.AddRemoteRequest` | دالة |
| `و_توي_جلوبال_إعداد_أضف_ريموت_سكرين` | `ow.tui.global_config.AddRemoteScreen` | دالة |
| `و_توي_جلوبال_إعداد_أضف_ريموت_سكرين_عند_بوتون_بريسيد` | `ow.tui.global_config.AddRemoteScreen.on_button_pressed` | دالة |
| `و_توي_جلوبال_إعداد_أضف_ريموت_سكرين_عند_ينبوت_سوبميتيد` | `ow.tui.global_config.AddRemoteScreen.on_input_submitted` | دالة |
| `و_توي_جلوبال_إعداد_أضف_ريموت_سكرين_كومبوس` | `ow.tui.global_config.AddRemoteScreen.compose` | دالة |
| `و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين` | `ow.tui.global_config.GlobalConfigScreen` | دالة |
| `و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_اكتيون_ساف` | `ow.tui.global_config.GlobalConfigScreen.action_save` | دالة |
| `و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_عند_بوتون_بريسيد` | `ow.tui.global_config.GlobalConfigScreen.on_button_pressed` | دالة |
| `و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_عند_خيار_قائمة_خيار_هيغليغتيد` | `ow.tui.global_config.GlobalConfigScreen.on_option_list_option_highlighted` | دالة |
| `و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_عند_ماونت` | `ow.tui.global_config.GlobalConfigScreen.on_mount` | دالة |
| `و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_كومبوس` | `ow.tui.global_config.GlobalConfigScreen.compose` | دالة |
| `و_توي_داشبورد_داشبورد_اب` | `ow.tui.dashboard.DashboardApp` | دالة |
| `و_توي_داشبورد_داشبورد_اب_اكتيون_كانسيل` | `ow.tui.dashboard.DashboardApp.action_cancel` | دالة |
| `و_توي_داشبورد_داشبورد_اب_عند_كوماند_باليت_خيار_هيغليغتيد` | `ow.tui.dashboard.DashboardApp.on_command_palette_option_highlighted` | دالة |
| `و_توي_داشبورد_داشبورد_اب_عند_كوماند_باليت_كلوسيد` | `ow.tui.dashboard.DashboardApp.on_command_palette_closed` | دالة |
| `و_توي_داشبورد_داشبورد_اب_عند_ماونت` | `ow.tui.dashboard.DashboardApp.on_mount` | دالة |
| `و_توي_داشبورد_داشبورد_اب_واتش_ثيم` | `ow.tui.dashboard.DashboardApp.watch_theme` | دالة |
| `و_توي_داشبورد_شغّل_داشبورد` | `ow.tui.dashboard.run_dashboard` | دالة |
| `و_توي_داشبورد_مين_سكرين` | `ow.tui.dashboard.MainScreen` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_ابلي` | `ow.tui.dashboard.MainScreen.action_apply` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_احذف` | `ow.tui.dashboard.MainScreen.action_remove` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_ارتشيف_توجل` | `ow.tui.dashboard.MainScreen.action_archive_toggle` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_افتح_يديتور` | `ow.tui.dashboard.MainScreen.action_open_editor` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_امسح_سجل` | `ow.tui.dashboard.MainScreen.action_clear_log` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_برون` | `ow.tui.dashboard.MainScreen.action_prune` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_بول` | `ow.tui.dashboard.MainScreen.action_pull` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_جديد_وركسباك` | `ow.tui.dashboard.MainScreen.action_new_workspace` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_ريباس` | `ow.tui.dashboard.MainScreen.action_rebase` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_ريسيت` | `ow.tui.dashboard.MainScreen.action_reset` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_ريكويست_كويت` | `ow.tui.dashboard.MainScreen.action_request_quit` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_ريلود_وركسباسيس` | `ow.tui.dashboard.MainScreen.action_reload_workspaces` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_ستاتوس_لوكال` | `ow.tui.dashboard.MainScreen.action_status_local` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_سويتش` | `ow.tui.dashboard.MainScreen.action_switch` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_فوكوس_التالي_بان` | `ow.tui.dashboard.MainScreen.action_focus_next_pane` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_فوكوس_بريفياوس_بان` | `ow.tui.dashboard.MainScreen.action_focus_previous_pane` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_فوكوس_ديتيل` | `ow.tui.dashboard.MainScreen.action_focus_detail` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_فيتش_ستاتوس` | `ow.tui.dashboard.MainScreen.action_fetch_status` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_كورسور_دون` | `ow.tui.dashboard.MainScreen.action_cursor_down` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_كورسور_وب` | `ow.tui.dashboard.MainScreen.action_cursor_up` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_موف` | `ow.tui.dashboard.MainScreen.action_move` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_هيلب` | `ow.tui.dashboard.MainScreen.action_help` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_يديت_إعداد` | `ow.tui.dashboard.MainScreen.action_edit_config` | دالة |
| `و_توي_داشبورد_مين_سكرين_اكتيون_يديت_جلوبال_إعداد` | `ow.tui.dashboard.MainScreen.action_edit_global_config` | دالة |
| `و_توي_داشبورد_مين_سكرين_ريفريش_ستاتوس` | `ow.tui.dashboard.MainScreen.refresh_status` | دالة |
| `و_توي_داشبورد_مين_سكرين_ريلود_وركسباسيس` | `ow.tui.dashboard.MainScreen.reload_workspaces` | دالة |
| `و_توي_داشبورد_مين_سكرين_شغّل_وبيراتيون` | `ow.tui.dashboard.MainScreen.run_operation` | دالة |
| `و_توي_داشبورد_مين_سكرين_عند_خيار_قائمة_خيار_هيغليغتيد` | `ow.tui.dashboard.MainScreen.on_option_list_option_highlighted` | دالة |
| `و_توي_داشبورد_مين_سكرين_عند_ريسيز` | `ow.tui.dashboard.MainScreen.on_resize` | دالة |
| `و_توي_داشبورد_مين_سكرين_عند_ماونت` | `ow.tui.dashboard.MainScreen.on_mount` | دالة |
| `و_توي_داشبورد_مين_سكرين_كومبوس` | `ow.tui.dashboard.MainScreen.compose` | دالة |
| `و_توي_داشبورد_هيلب_سكرين` | `ow.tui.dashboard.HelpScreen` | دالة |
| `و_توي_داشبورد_هيلب_سكرين_عند_بوتون_بريسيد` | `ow.tui.dashboard.HelpScreen.on_button_pressed` | دالة |
| `و_توي_داشبورد_هيلب_سكرين_عند_مفتاح` | `ow.tui.dashboard.HelpScreen.on_key` | دالة |
| `و_توي_داشبورد_هيلب_سكرين_كومبوس` | `ow.tui.dashboard.HelpScreen.compose` | دالة |
| `و_توي_داشبورد_وركسباك_ينتري` | `ow.tui.dashboard.WorkspaceEntry` | دالة |
| `و_توي_رونير_توي_سينك` | `ow.tui.runner.TuiSink` | دالة |
| `و_توي_وركسباك_فورمس_برومبت_سكرين` | `ow.tui.workspace_forms.PromptScreen` | دالة |
| `و_توي_وركسباك_فورمس_برومبت_سكرين_عند_بوتون_بريسيد` | `ow.tui.workspace_forms.PromptScreen.on_button_pressed` | دالة |
| `و_توي_وركسباك_فورمس_برومبت_سكرين_عند_ينبوت_سوبميتيد` | `ow.tui.workspace_forms.PromptScreen.on_input_submitted` | دالة |
| `و_توي_وركسباك_فورمس_برومبت_سكرين_كومبوس` | `ow.tui.workspace_forms.PromptScreen.compose` | دالة |
| `و_توي_وركسباك_فورمس_جديد_وركسباك_ريكويست` | `ow.tui.workspace_forms.NewWorkspaceRequest` | دالة |
| `و_توي_وركسباك_فورمس_جديد_وركسباك_سكرين` | `ow.tui.workspace_forms.NewWorkspaceScreen` | دالة |
| `و_توي_وركسباك_فورمس_جديد_وركسباك_سكرين_عند_بوتون_بريسيد` | `ow.tui.workspace_forms.NewWorkspaceScreen.on_button_pressed` | دالة |
| `و_توي_وركسباك_فورمس_جديد_وركسباك_سكرين_عند_ينبوت_سوبميتيد` | `ow.tui.workspace_forms.NewWorkspaceScreen.on_input_submitted` | دالة |
| `و_توي_وركسباك_فورمس_جديد_وركسباك_سكرين_كومبوس` | `ow.tui.workspace_forms.NewWorkspaceScreen.compose` | دالة |
| `و_توي_وركسباك_فورمس_سويتش_ريكويست` | `ow.tui.workspace_forms.SwitchRequest` | دالة |
| `و_توي_وركسباك_فورمس_سويتش_سكرين` | `ow.tui.workspace_forms.SwitchScreen` | دالة |
| `و_توي_وركسباك_فورمس_سويتش_سكرين_عند_بوتون_بريسيد` | `ow.tui.workspace_forms.SwitchScreen.on_button_pressed` | دالة |
| `و_توي_وركسباك_فورمس_سويتش_سكرين_عند_ينبوت_سوبميتيد` | `ow.tui.workspace_forms.SwitchScreen.on_input_submitted` | دالة |
| `و_توي_وركسباك_فورمس_سويتش_سكرين_كومبوس` | `ow.tui.workspace_forms.SwitchScreen.compose` | دالة |
| `و_توي_وركسباك_فورمس_فارس_يديتور` | `ow.tui.workspace_forms.VarsEditor` | دالة |
| `و_توي_وركسباك_فورمس_فارس_يديتور_اكتيون_يديت_سيل` | `ow.tui.workspace_forms.VarsEditor.action_edit_cell` | دالة |
| `و_توي_وركسباك_فورمس_فارس_يديتور_جلب_فارس` | `ow.tui.workspace_forms.VarsEditor.get_vars` | دالة |
| `و_توي_وركسباك_فورمس_فارس_يديتور_عند_بوتون_بريسيد` | `ow.tui.workspace_forms.VarsEditor.on_button_pressed` | دالة |
| `و_توي_وركسباك_فورمس_فارس_يديتور_كومبوس` | `ow.tui.workspace_forms.VarsEditor.compose` | دالة |
| `و_توي_وركسباك_فورمس_وركسباك_إعداد_سكرين` | `ow.tui.workspace_forms.WorkspaceConfigScreen` | دالة |
| `و_توي_وركسباك_فورمس_وركسباك_إعداد_سكرين_عند_بوتون_بريسيد` | `ow.tui.workspace_forms.WorkspaceConfigScreen.on_button_pressed` | دالة |
| `و_توي_وركسباك_فورمس_وركسباك_إعداد_سكرين_عند_ينبوت_سوبميتيد` | `ow.tui.workspace_forms.WorkspaceConfigScreen.on_input_submitted` | دالة |
| `و_توي_وركسباك_فورمس_وركسباك_إعداد_سكرين_كومبوس` | `ow.tui.workspace_forms.WorkspaceConfigScreen.compose` | دالة |
| `و_توي_ويدجيتس_سانيتيز_يد` | `ow.tui.widgets.sanitize_id` | دالة |
| `و_توي_ويدجيتس_فريد_سلوجس` | `ow.tui.widgets.unique_slugs` | دالة |
| `و_توي_ويدجيتس_كونفيرم_ديالوج` | `ow.tui.widgets.ConfirmDialog` | دالة |
| `و_توي_ويدجيتس_كونفيرم_ديالوج_عند_بوتون_بريسيد` | `ow.tui.widgets.ConfirmDialog.on_button_pressed` | دالة |
| `و_توي_ويدجيتس_كونفيرم_ديالوج_كومبوس` | `ow.tui.widgets.ConfirmDialog.compose` | دالة |
| `و_توي_ويدجيتس_لابيليد_ينبوت` | `ow.tui.widgets.LabeledInput` | دالة |
| `و_توي_ويدجيتس_لابيليد_ينبوت_ضبط_خطأ` | `ow.tui.widgets.LabeledInput.set_error` | دالة |
| `و_توي_ويدجيتس_لابيليد_ينبوت_ضبط_ينابليد` | `ow.tui.widgets.LabeledInput.set_enabled` | دالة |
| `و_توي_ويدجيتس_لابيليد_ينبوت_عند_ماونت` | `ow.tui.widgets.LabeledInput.on_mount` | دالة |
| `و_توي_ويدجيتس_لابيليد_ينبوت_كومبوس` | `ow.tui.widgets.LabeledInput.compose` | دالة |
| `و_توي_ويدجيتس_وبيراتيون_سجل` | `ow.tui.widgets.OperationLog` | دالة |
| `و_توي_ويدجيتس_وبيراتيون_سجل_اكتيون_سكرول_دون` | `ow.tui.widgets.OperationLog.action_scroll_down` | دالة |
| `و_توي_ويدجيتس_وبيراتيون_سجل_اكتيون_سكرول_نهاية` | `ow.tui.widgets.OperationLog.action_scroll_end` | دالة |
| `و_توي_ويدجيتس_وبيراتيون_سجل_اكتيون_سكرول_هوم` | `ow.tui.widgets.OperationLog.action_scroll_home` | دالة |
| `و_توي_ويدجيتس_وبيراتيون_سجل_اكتيون_سكرول_وب` | `ow.tui.widgets.OperationLog.action_scroll_up` | دالة |
| `و_توي_ويدجيتس_وركسباك_ديتيل` | `ow.tui.widgets.WorkspaceDetail` | دالة |
| `و_توي_ويدجيتس_وركسباك_ديتيل_شو_إعداد_فقط` | `ow.tui.widgets.WorkspaceDetail.show_config_only` | دالة |
| `و_توي_ويدجيتس_وركسباك_ديتيل_شو_ستاتوس` | `ow.tui.widgets.WorkspaceDetail.show_status` | دالة |
| `و_كوماندس_ابلي_كمد_ابلي` | `ow.commands.apply.cmd_apply` | دالة |
| `و_كوماندس_ارتشيف_ارتشيفيد_وركسباسيس` | `ow.commands.archive.archived_workspaces` | دالة |
| `و_كوماندس_ارتشيف_كمد_ارتشيف` | `ow.commands.archive.cmd_archive` | دالة |
| `و_كوماندس_ارتشيف_كمد_ونارتشيف` | `ow.commands.archive.cmd_unarchive` | دالة |
| `و_كوماندس_ارتشيف_يكسيكوت_ارتشيف` | `ow.commands.archive.execute_archive` | دالة |
| `و_كوماندس_ارتشيف_يكسيكوت_ونارتشيف` | `ow.commands.archive.execute_unarchive` | دالة |
| `و_كوماندس_افتح_كمد_افتح` | `ow.commands.open.cmd_open` | دالة |
| `و_كوماندس_برون_كمد_برون` | `ow.commands.prune.cmd_prune` | دالة |
| `و_كوماندس_بول_جاثير_بول_فاكتس` | `ow.commands.pull.gather_pull_facts` | دالة |
| `و_كوماندس_بول_كمد_بول` | `ow.commands.pull.cmd_pull` | دالة |
| `و_كوماندس_تيمبلاتيس_كمد_تيمبلاتيس` | `ow.commands.templates.cmd_templates` | دالة |
| `و_كوماندس_رم_ريبو_ريموفال` | `ow.commands.rm.RepoRemoval` | دالة |
| `و_كوماندس_رم_سورفي_ريموفال` | `ow.commands.rm.survey_removal` | دالة |
| `و_كوماندس_رم_كمد_رم` | `ow.commands.rm.cmd_rm` | دالة |
| `و_كوماندس_رم_يكسيكوت_ريموفال` | `ow.commands.rm.execute_removal` | دالة |
| `و_كوماندس_ريباس_جاثير_فاكتس` | `ow.commands.rebase.gather_facts` | دالة |
| `و_كوماندس_ريباس_كمد_ريباس` | `ow.commands.rebase.cmd_rebase` | دالة |
| `و_كوماندس_ريسيت_جاثير_ريسيت_فاكتس` | `ow.commands.reset.gather_reset_facts` | دالة |
| `و_كوماندس_ريسيت_كمد_ريسيت` | `ow.commands.reset.cmd_reset` | دالة |
| `و_كوماندس_ستاتوس_كمد_ستاتوس` | `ow.commands.status.cmd_status` | دالة |
| `و_كوماندس_سويتش_جاثير_سويتش_فاكتس` | `ow.commands.switch.gather_switch_facts` | دالة |
| `و_كوماندس_سويتش_كمد_سويتش` | `ow.commands.switch.cmd_switch` | دالة |
| `و_كوماندس_شيل_ينيت_كمد_شيل_ينيت` | `ow.commands.shell_init.cmd_shell_init` | دالة |
| `و_كوماندس_فيتش_كمد_فيتش` | `ow.commands.fetch.cmd_fetch` | دالة |
| `و_كوماندس_كد_كمد_كد` | `ow.commands.cd.cmd_cd` | دالة |
| `و_كوماندس_لس_كمد_لس` | `ow.commands.ls.cmd_ls` | دالة |
| `و_كوماندس_مف_ريسولف_ديست` | `ow.commands.mv.resolve_dest` | دالة |
| `و_كوماندس_مف_كمد_مف` | `ow.commands.mv.cmd_mv` | دالة |
| `و_كوماندس_مف_يكسيكوت_موف` | `ow.commands.mv.execute_move` | دالة |
| `و_كوماندس_ينيت_كمد_ينيت` | `ow.commands.init.cmd_init` | دالة |
| `و_توي_جلوبال_إعداد_أضف_ريموت_سكرين_افتراضي_CSS` | `ow.tui.global_config.AddRemoteScreen.DEFAULT_CSS` | ثابت |
| `و_توي_جلوبال_إعداد_جلوبال_إعداد_سكرين_افتراضي_CSS` | `ow.tui.global_config.GlobalConfigScreen.DEFAULT_CSS` | ثابت |
| `و_توي_داشبورد_داشبورد_اب_TITLE` | `ow.tui.dashboard.DashboardApp.TITLE` | ثابت |
| `و_توي_داشبورد_داشبورد_اب_افتراضي_CSS` | `ow.tui.dashboard.DashboardApp.DEFAULT_CSS` | ثابت |
| `و_توي_داشبورد_مين_سكرين_CSS` | `ow.tui.dashboard.MainScreen.CSS` | ثابت |
| `و_توي_داشبورد_هيلب_سكرين_افتراضي_CSS` | `ow.tui.dashboard.HelpScreen.DEFAULT_CSS` | ثابت |
| `و_توي_رونير_TYPE_تشيكينج` | `ow.tui.runner.TYPE_CHECKING` | ثابت |
| `و_توي_وركسباك_فورمس_برومبت_سكرين_افتراضي_CSS` | `ow.tui.workspace_forms.PromptScreen.DEFAULT_CSS` | ثابت |
| `و_توي_وركسباك_فورمس_جديد_وركسباك_سكرين_افتراضي_CSS` | `ow.tui.workspace_forms.NewWorkspaceScreen.DEFAULT_CSS` | ثابت |
| `و_توي_وركسباك_فورمس_سويتش_سكرين_افتراضي_CSS` | `ow.tui.workspace_forms.SwitchScreen.DEFAULT_CSS` | ثابت |
| `و_توي_وركسباك_فورمس_فارس_يديتور_افتراضي_CSS` | `ow.tui.workspace_forms.VarsEditor.DEFAULT_CSS` | ثابت |
| `و_توي_وركسباك_فورمس_وركسباك_إعداد_سكرين_افتراضي_CSS` | `ow.tui.workspace_forms.WorkspaceConfigScreen.DEFAULT_CSS` | ثابت |
| `و_توي_ويدجيتس_كونفيرم_ديالوج_AUTO_FOCUS` | `ow.tui.widgets.ConfirmDialog.AUTO_FOCUS` | ثابت |
| `و_توي_ويدجيتس_كونفيرم_ديالوج_افتراضي_CSS` | `ow.tui.widgets.ConfirmDialog.DEFAULT_CSS` | ثابت |
| `و_توي_ويدجيتس_لابيليد_ينبوت_افتراضي_CSS` | `ow.tui.widgets.LabeledInput.DEFAULT_CSS` | ثابت |
| `و_توي_ويدجيتس_وبيراتيون_سجل_افتراضي_CSS` | `ow.tui.widgets.OperationLog.DEFAULT_CSS` | ثابت |
| `و_توي_ويدجيتس_وركسباك_ديتيل_افتراضي_CSS` | `ow.tui.widgets.WorkspaceDetail.DEFAULT_CSS` | ثابت |
| `و_كوماندس_تيمبلاتيس_اوتداتيد` | `ow.commands.templates.OUTDATED` | ثابت |
