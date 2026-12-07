# مكتبة ctf_term للغة APL

مكتبة ctfterm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ctfterm`.

## التثبيت

```
عمار مكتبة تحميل ctf_term
```

أو من داخل مشروعك:

```apl
استورد ctfterm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ctfterm`، فلازم تكون متسطبة:

```
pip install ctf-term
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 95، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كتفتيرم_باثس_جلب_إعداد_مسار` | `ctfterm.paths.get_config_path` | دالة |
| `كتفتيرم_باثس_جلب_باكس_دير` | `ctfterm.paths.get_packs_dir` | دالة |
| `كتفتيرم_باثس_جلب_بيانات_دير` | `ctfterm.paths.get_data_dir` | دالة |
| `كتفتيرم_باثس_جلب_دب_مسار` | `ctfterm.paths.get_db_path` | دالة |
| `كتفتيرم_باكس_حمّل_باك` | `ctfterm.packs.load_pack` | دالة |
| `كتفتيرم_باكس_يمبورت_باك` | `ctfterm.packs.import_pack` | دالة |
| `كتفتيرم_توي_اب_CTF_تيرم_اب` | `ctfterm.tui.app.CTFTermApp` | دالة |
| `كتفتيرم_توي_اب_CTF_تيرم_اب_اكتيون_توجل_ثيم` | `ctfterm.tui.app.CTFTermApp.action_toggle_theme` | دالة |
| `كتفتيرم_توي_اب_CTF_تيرم_اب_اكتيون_سكوريبورد` | `ctfterm.tui.app.CTFTermApp.action_scoreboard` | دالة |
| `كتفتيرم_توي_اب_CTF_تيرم_اب_اكتيون_كويت` | `ctfterm.tui.app.CTFTermApp.action_quit` | دالة |
| `كتفتيرم_توي_اب_CTF_تيرم_اب_اكتيون_هيلب` | `ctfterm.tui.app.CTFTermApp.action_help` | دالة |
| `كتفتيرم_توي_اب_CTF_تيرم_اب_كومبوس` | `ctfterm.tui.app.CTFTermApp.compose` | دالة |
| `كتفتيرم_توي_اب_شغّل_اب` | `ctfterm.tui.app.run_app` | دالة |
| `كتفتيرم_توي_عروض_اباوت_اباوت_عرض` | `ctfterm.tui.views.about.AboutView` | دالة |
| `كتفتيرم_توي_عروض_اباوت_اباوت_عرض_اكتيون_باك` | `ctfterm.tui.views.about.AboutView.action_back` | دالة |
| `كتفتيرم_توي_عروض_اباوت_اباوت_عرض_عند_ماونت` | `ctfterm.tui.views.about.AboutView.on_mount` | دالة |
| `كتفتيرم_توي_عروض_اباوت_اباوت_عرض_كومبوس` | `ctfterm.tui.views.about.AboutView.compose` | دالة |
| `كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض` | `ctfterm.tui.views.challenge_detail.ChallengeDetailView` | دالة |
| `كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_اكتيون_باك` | `ctfterm.tui.views.challenge_detail.ChallengeDetailView.action_back` | دالة |
| `كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_اكتيون_سوبميت` | `ctfterm.tui.views.challenge_detail.ChallengeDetailView.action_submit` | دالة |
| `كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_اكتيون_هينت` | `ctfterm.tui.views.challenge_detail.ChallengeDetailView.action_hint` | دالة |
| `كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_عند_بوتون_بريسيد` | `ctfterm.tui.views.challenge_detail.ChallengeDetailView.on_button_pressed` | دالة |
| `كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_عند_ماونت` | `ctfterm.tui.views.challenge_detail.ChallengeDetailView.on_mount` | دالة |
| `كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_كومبوس` | `ctfterm.tui.views.challenge_detail.ChallengeDetailView.compose` | دالة |
| `كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض` | `ctfterm.tui.views.challenges.ChallengeListView` | دالة |
| `كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_اكتيون_سوبميت` | `ctfterm.tui.views.challenges.ChallengeListView.action_submit` | دالة |
| `كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_اكتيون_سيرتش` | `ctfterm.tui.views.challenges.ChallengeListView.action_search` | دالة |
| `كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_اكتيون_صفّي_كاتيجوري` | `ctfterm.tui.views.challenges.ChallengeListView.action_filter_category` | دالة |
| `كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_اكتيون_عرض_ديتيل` | `ctfterm.tui.views.challenges.ChallengeListView.action_view_detail` | دالة |
| `كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_ريفريش_تابل` | `ctfterm.tui.views.challenges.ChallengeListView.refresh_table` | دالة |
| `كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_عند_ماونت` | `ctfterm.tui.views.challenges.ChallengeListView.on_mount` | دالة |
| `كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_عند_ينبوت_تشانجيد` | `ctfterm.tui.views.challenges.ChallengeListView.on_input_changed` | دالة |
| `كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_كومبوس` | `ctfterm.tui.views.challenges.ChallengeListView.compose` | دالة |
| `كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض` | `ctfterm.tui.views.scoreboard.ScoreboardView` | دالة |
| `كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض_اكتيون_باك` | `ctfterm.tui.views.scoreboard.ScoreboardView.action_back` | دالة |
| `كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض_ريفريش_تابل` | `ctfterm.tui.views.scoreboard.ScoreboardView.refresh_table` | دالة |
| `كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض_عند_ماونت` | `ctfterm.tui.views.scoreboard.ScoreboardView.on_mount` | دالة |
| `كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض_كومبوس` | `ctfterm.tui.views.scoreboard.ScoreboardView.compose` | دالة |
| `كتفتيرم_توي_عروض_هوم_هوم_عرض` | `ctfterm.tui.views.home.HomeView` | دالة |
| `كتفتيرم_توي_عروض_هوم_هوم_عرض_عند_بوتون_بريسيد` | `ctfterm.tui.views.home.HomeView.on_button_pressed` | دالة |
| `كتفتيرم_توي_عروض_هوم_هوم_عرض_عند_ماونت` | `ctfterm.tui.views.home.HomeView.on_mount` | دالة |
| `كتفتيرم_توي_عروض_هوم_هوم_عرض_كومبوس` | `ctfterm.tui.views.home.HomeView.compose` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_سوبميت_ديالوج` | `ctfterm.tui.widgets.dialogs.SubmitDialog` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_سوبميت_ديالوج_اكتيون_أغلق` | `ctfterm.tui.widgets.dialogs.SubmitDialog.action_close` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_سوبميت_ديالوج_عند_بوتون_بريسيد` | `ctfterm.tui.widgets.dialogs.SubmitDialog.on_button_pressed` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_سوبميت_ديالوج_كومبوس` | `ctfterm.tui.widgets.dialogs.SubmitDialog.compose` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_كونفيرم_ديالوج` | `ctfterm.tui.widgets.dialogs.ConfirmDialog` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_كونفيرم_ديالوج_عند_بوتون_بريسيد` | `ctfterm.tui.widgets.dialogs.ConfirmDialog.on_button_pressed` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_كونفيرم_ديالوج_كومبوس` | `ctfterm.tui.widgets.dialogs.ConfirmDialog.compose` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_هينت_ديالوج` | `ctfterm.tui.widgets.dialogs.HintDialog` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_هينت_ديالوج_اكتيون_أغلق` | `ctfterm.tui.widgets.dialogs.HintDialog.action_close` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_هينت_ديالوج_عند_بوتون_بريسيد` | `ctfterm.tui.widgets.dialogs.HintDialog.on_button_pressed` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_هينت_ديالوج_كومبوس` | `ctfterm.tui.widgets.dialogs.HintDialog.compose` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_وسير_سيليكت_ديالوج` | `ctfterm.tui.widgets.dialogs.UserSelectDialog` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_وسير_سيليكت_ديالوج_اكتيون_أغلق` | `ctfterm.tui.widgets.dialogs.UserSelectDialog.action_close` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_وسير_سيليكت_ديالوج_عند_بوتون_بريسيد` | `ctfterm.tui.widgets.dialogs.UserSelectDialog.on_button_pressed` | دالة |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_وسير_سيليكت_ديالوج_كومبوس` | `ctfterm.tui.widgets.dialogs.UserSelectDialog.compose` | دالة |
| `كتفتيرم_توي_ويدجيتس_فوتير_فوتير` | `ctfterm.tui.widgets.footer.Footer` | دالة |
| `كتفتيرم_توي_ويدجيتس_فوتير_فوتير_ريندير` | `ctfterm.tui.widgets.footer.Footer.render` | دالة |
| `كتفتيرم_دب_جلب_كونيكتيون` | `ctfterm.db.get_connection` | دالة |
| `كتفتيرم_دب_ينيت_دب` | `ctfterm.db.init_db` | دالة |
| `كتفتيرم_سيتينجس_جلب_سيتينج` | `ctfterm.settings.get_setting` | دالة |
| `كتفتيرم_سيتينجس_حمّل_سيتينجس` | `ctfterm.settings.load_settings` | دالة |
| `كتفتيرم_سيتينجس_ساف_سيتينجس` | `ctfterm.settings.save_settings` | دالة |
| `كتفتيرم_سيتينجس_ضبط_سيتينج` | `ctfterm.settings.set_setting` | دالة |
| `كتفتيرم_سيرفيسيس_أعلام_فيريفي_علم_سيرفيك` | `ctfterm.services.flags.verify_flag_service` | دالة |
| `كتفتيرم_سيرفيسيس_تشالينجيس_جلب_تشالينج_سيرفيك` | `ctfterm.services.challenges.get_challenge_service` | دالة |
| `كتفتيرم_سيرفيسيس_تشالينجيس_جلب_كاتيجوريس` | `ctfterm.services.challenges.get_categories` | دالة |
| `كتفتيرم_سيرفيسيس_تشالينجيس_قائمة_تشالينجيس` | `ctfterm.services.challenges.list_challenges` | دالة |
| `كتفتيرم_سيرفيسيس_سكوريبورد_جلب_سكوريبورد_سيرفيك` | `ctfterm.services.scoreboard.get_scoreboard_service` | دالة |
| `كتفتيرم_سيرفيسيس_وسيرس_جلب_وسير_حسب_اسم` | `ctfterm.services.users.get_user_by_name` | دالة |
| `كتفتيرم_سيرفيسيس_وسيرس_قائمة_وسيرس` | `ctfterm.services.users.list_users` | دالة |
| `كتفتيرم_سيرفيسيس_وسيرس_ينسور_وسير_سيرفيك` | `ctfterm.services.users.ensure_user_service` | دالة |
| `كتفتيرم_سيكوريتي_فيريفي_علم` | `ctfterm.security.verify_flag` | دالة |
| `كتفتيرم_سيكوريتي_هاش_علم` | `ctfterm.security.hash_flag` | دالة |
| `كتفتيرم_كلي_توي` | `ctfterm.cli.tui` | دالة |
| `كتفتيرم_كلي_سكوريبورد` | `ctfterm.cli.scoreboard` | دالة |
| `كتفتيرم_كلي_سوبميت` | `ctfterm.cli.submit` | دالة |
| `كتفتيرم_كلي_شو` | `ctfterm.cli.show` | دالة |
| `كتفتيرم_كلي_فيرسيون` | `ctfterm.cli.version` | دالة |
| `كتفتيرم_كلي_قائمة` | `ctfterm.cli.list` | دالة |
| `كتفتيرم_كلي_ماك_علم_هاش` | `ctfterm.cli.make_flag_hash` | دالة |
| `كتفتيرم_كلي_هينت` | `ctfterm.cli.hint` | دالة |
| `كتفتيرم_كلي_يمبورت_باك` | `ctfterm.cli.import_pack` | دالة |
| `كتفتيرم_كلي_ينيت` | `ctfterm.cli.init` | دالة |
| `كتفتيرم_موديل_إنشاء_وسير` | `ctfterm.model.create_user` | دالة |
| `كتفتيرم_موديل_جد_وسير` | `ctfterm.model.find_user` | دالة |
| `كتفتيرم_موديل_جلب_تشالينج` | `ctfterm.model.get_challenge` | دالة |
| `كتفتيرم_موديل_جلب_سكوريبورد` | `ctfterm.model.get_scoreboard` | دالة |
| `كتفتيرم_موديل_جلب_كل_تشالينجيس` | `ctfterm.model.get_all_challenges` | دالة |
| `كتفتيرم_موديل_جلب_كل_وسيرس` | `ctfterm.model.get_all_users` | دالة |
| `كتفتيرم_موديل_ريكورد_سولف` | `ctfterm.model.record_solve` | دالة |
| `كتفتيرم_موديل_هل_سولفيد` | `ctfterm.model.is_solved` | دالة |
| `كتفتيرم_موديل_وبسيرت_تشالينج` | `ctfterm.model.upsert_challenge` | دالة |
| `كتفتيرم_موديل_ينسور_وسير` | `ctfterm.model.ensure_user` | دالة |
| `كتفتيرم_توي_اب_CTF_تيرم_اب_CSS_PATH` | `ctfterm.tui.app.CTFTermApp.CSS_PATH` | ثابت |
| `كتفتيرم_توي_اب_CTF_تيرم_اب_TITLE` | `ctfterm.tui.app.CTFTermApp.TITLE` | ثابت |
| `كتفتيرم_توي_عروض_اباوت_اباوت_عرض_افتراضي_CSS` | `ctfterm.tui.views.about.AboutView.DEFAULT_CSS` | ثابت |
| `كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_افتراضي_CSS` | `ctfterm.tui.views.challenge_detail.ChallengeDetailView.DEFAULT_CSS` | ثابت |
| `كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_افتراضي_CSS` | `ctfterm.tui.views.challenges.ChallengeListView.DEFAULT_CSS` | ثابت |
| `كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض_افتراضي_CSS` | `ctfterm.tui.views.scoreboard.ScoreboardView.DEFAULT_CSS` | ثابت |
| `كتفتيرم_توي_عروض_هوم_هوم_عرض_افتراضي_CSS` | `ctfterm.tui.views.home.HomeView.DEFAULT_CSS` | ثابت |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_سوبميت_ديالوج_افتراضي_CSS` | `ctfterm.tui.widgets.dialogs.SubmitDialog.DEFAULT_CSS` | ثابت |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_كونفيرم_ديالوج_افتراضي_CSS` | `ctfterm.tui.widgets.dialogs.ConfirmDialog.DEFAULT_CSS` | ثابت |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_هينت_ديالوج_افتراضي_CSS` | `ctfterm.tui.widgets.dialogs.HintDialog.DEFAULT_CSS` | ثابت |
| `كتفتيرم_توي_ويدجيتس_ديالوجس_وسير_سيليكت_ديالوج_افتراضي_CSS` | `ctfterm.tui.widgets.dialogs.UserSelectDialog.DEFAULT_CSS` | ثابت |
