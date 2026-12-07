"""مولّد تلقائياً — مكتبة ctf_term لـ APL.

مكتبة ctfterm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ctfterm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CTF_TERM_FUNCS = {
    "كتفتيرم_باثس_جلب_إعداد_مسار": "ctfterm.paths.get_config_path",
    "كتفتيرم_باثس_جلب_باكس_دير": "ctfterm.paths.get_packs_dir",
    "كتفتيرم_باثس_جلب_بيانات_دير": "ctfterm.paths.get_data_dir",
    "كتفتيرم_باثس_جلب_دب_مسار": "ctfterm.paths.get_db_path",
    "كتفتيرم_باكس_حمّل_باك": "ctfterm.packs.load_pack",
    "كتفتيرم_باكس_يمبورت_باك": "ctfterm.packs.import_pack",
    "كتفتيرم_توي_اب_CTF_تيرم_اب": "ctfterm.tui.app.CTFTermApp",
    "كتفتيرم_توي_اب_CTF_تيرم_اب_اكتيون_توجل_ثيم": "ctfterm.tui.app.CTFTermApp.action_toggle_theme",
    "كتفتيرم_توي_اب_CTF_تيرم_اب_اكتيون_سكوريبورد": "ctfterm.tui.app.CTFTermApp.action_scoreboard",
    "كتفتيرم_توي_اب_CTF_تيرم_اب_اكتيون_كويت": "ctfterm.tui.app.CTFTermApp.action_quit",
    "كتفتيرم_توي_اب_CTF_تيرم_اب_اكتيون_هيلب": "ctfterm.tui.app.CTFTermApp.action_help",
    "كتفتيرم_توي_اب_CTF_تيرم_اب_كومبوس": "ctfterm.tui.app.CTFTermApp.compose",
    "كتفتيرم_توي_اب_شغّل_اب": "ctfterm.tui.app.run_app",
    "كتفتيرم_توي_عروض_اباوت_اباوت_عرض": "ctfterm.tui.views.about.AboutView",
    "كتفتيرم_توي_عروض_اباوت_اباوت_عرض_اكتيون_باك": "ctfterm.tui.views.about.AboutView.action_back",
    "كتفتيرم_توي_عروض_اباوت_اباوت_عرض_عند_ماونت": "ctfterm.tui.views.about.AboutView.on_mount",
    "كتفتيرم_توي_عروض_اباوت_اباوت_عرض_كومبوس": "ctfterm.tui.views.about.AboutView.compose",
    "كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض": "ctfterm.tui.views.challenge_detail.ChallengeDetailView",
    "كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_اكتيون_باك": "ctfterm.tui.views.challenge_detail.ChallengeDetailView.action_back",
    "كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_اكتيون_سوبميت": "ctfterm.tui.views.challenge_detail.ChallengeDetailView.action_submit",
    "كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_اكتيون_هينت": "ctfterm.tui.views.challenge_detail.ChallengeDetailView.action_hint",
    "كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_عند_بوتون_بريسيد": "ctfterm.tui.views.challenge_detail.ChallengeDetailView.on_button_pressed",
    "كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_عند_ماونت": "ctfterm.tui.views.challenge_detail.ChallengeDetailView.on_mount",
    "كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_كومبوس": "ctfterm.tui.views.challenge_detail.ChallengeDetailView.compose",
    "كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض": "ctfterm.tui.views.challenges.ChallengeListView",
    "كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_اكتيون_سوبميت": "ctfterm.tui.views.challenges.ChallengeListView.action_submit",
    "كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_اكتيون_سيرتش": "ctfterm.tui.views.challenges.ChallengeListView.action_search",
    "كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_اكتيون_صفّي_كاتيجوري": "ctfterm.tui.views.challenges.ChallengeListView.action_filter_category",
    "كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_اكتيون_عرض_ديتيل": "ctfterm.tui.views.challenges.ChallengeListView.action_view_detail",
    "كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_ريفريش_تابل": "ctfterm.tui.views.challenges.ChallengeListView.refresh_table",
    "كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_عند_ماونت": "ctfterm.tui.views.challenges.ChallengeListView.on_mount",
    "كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_عند_ينبوت_تشانجيد": "ctfterm.tui.views.challenges.ChallengeListView.on_input_changed",
    "كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_كومبوس": "ctfterm.tui.views.challenges.ChallengeListView.compose",
    "كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض": "ctfterm.tui.views.scoreboard.ScoreboardView",
    "كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض_اكتيون_باك": "ctfterm.tui.views.scoreboard.ScoreboardView.action_back",
    "كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض_ريفريش_تابل": "ctfterm.tui.views.scoreboard.ScoreboardView.refresh_table",
    "كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض_عند_ماونت": "ctfterm.tui.views.scoreboard.ScoreboardView.on_mount",
    "كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض_كومبوس": "ctfterm.tui.views.scoreboard.ScoreboardView.compose",
    "كتفتيرم_توي_عروض_هوم_هوم_عرض": "ctfterm.tui.views.home.HomeView",
    "كتفتيرم_توي_عروض_هوم_هوم_عرض_عند_بوتون_بريسيد": "ctfterm.tui.views.home.HomeView.on_button_pressed",
    "كتفتيرم_توي_عروض_هوم_هوم_عرض_عند_ماونت": "ctfterm.tui.views.home.HomeView.on_mount",
    "كتفتيرم_توي_عروض_هوم_هوم_عرض_كومبوس": "ctfterm.tui.views.home.HomeView.compose",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_سوبميت_ديالوج": "ctfterm.tui.widgets.dialogs.SubmitDialog",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_سوبميت_ديالوج_اكتيون_أغلق": "ctfterm.tui.widgets.dialogs.SubmitDialog.action_close",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_سوبميت_ديالوج_عند_بوتون_بريسيد": "ctfterm.tui.widgets.dialogs.SubmitDialog.on_button_pressed",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_سوبميت_ديالوج_كومبوس": "ctfterm.tui.widgets.dialogs.SubmitDialog.compose",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_كونفيرم_ديالوج": "ctfterm.tui.widgets.dialogs.ConfirmDialog",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_كونفيرم_ديالوج_عند_بوتون_بريسيد": "ctfterm.tui.widgets.dialogs.ConfirmDialog.on_button_pressed",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_كونفيرم_ديالوج_كومبوس": "ctfterm.tui.widgets.dialogs.ConfirmDialog.compose",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_هينت_ديالوج": "ctfterm.tui.widgets.dialogs.HintDialog",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_هينت_ديالوج_اكتيون_أغلق": "ctfterm.tui.widgets.dialogs.HintDialog.action_close",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_هينت_ديالوج_عند_بوتون_بريسيد": "ctfterm.tui.widgets.dialogs.HintDialog.on_button_pressed",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_هينت_ديالوج_كومبوس": "ctfterm.tui.widgets.dialogs.HintDialog.compose",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_وسير_سيليكت_ديالوج": "ctfterm.tui.widgets.dialogs.UserSelectDialog",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_وسير_سيليكت_ديالوج_اكتيون_أغلق": "ctfterm.tui.widgets.dialogs.UserSelectDialog.action_close",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_وسير_سيليكت_ديالوج_عند_بوتون_بريسيد": "ctfterm.tui.widgets.dialogs.UserSelectDialog.on_button_pressed",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_وسير_سيليكت_ديالوج_كومبوس": "ctfterm.tui.widgets.dialogs.UserSelectDialog.compose",
    "كتفتيرم_توي_ويدجيتس_فوتير_فوتير": "ctfterm.tui.widgets.footer.Footer",
    "كتفتيرم_توي_ويدجيتس_فوتير_فوتير_ريندير": "ctfterm.tui.widgets.footer.Footer.render",
    "كتفتيرم_دب_جلب_كونيكتيون": "ctfterm.db.get_connection",
    "كتفتيرم_دب_ينيت_دب": "ctfterm.db.init_db",
    "كتفتيرم_سيتينجس_جلب_سيتينج": "ctfterm.settings.get_setting",
    "كتفتيرم_سيتينجس_حمّل_سيتينجس": "ctfterm.settings.load_settings",
    "كتفتيرم_سيتينجس_ساف_سيتينجس": "ctfterm.settings.save_settings",
    "كتفتيرم_سيتينجس_ضبط_سيتينج": "ctfterm.settings.set_setting",
    "كتفتيرم_سيرفيسيس_أعلام_فيريفي_علم_سيرفيك": "ctfterm.services.flags.verify_flag_service",
    "كتفتيرم_سيرفيسيس_تشالينجيس_جلب_تشالينج_سيرفيك": "ctfterm.services.challenges.get_challenge_service",
    "كتفتيرم_سيرفيسيس_تشالينجيس_جلب_كاتيجوريس": "ctfterm.services.challenges.get_categories",
    "كتفتيرم_سيرفيسيس_تشالينجيس_قائمة_تشالينجيس": "ctfterm.services.challenges.list_challenges",
    "كتفتيرم_سيرفيسيس_سكوريبورد_جلب_سكوريبورد_سيرفيك": "ctfterm.services.scoreboard.get_scoreboard_service",
    "كتفتيرم_سيرفيسيس_وسيرس_جلب_وسير_حسب_اسم": "ctfterm.services.users.get_user_by_name",
    "كتفتيرم_سيرفيسيس_وسيرس_قائمة_وسيرس": "ctfterm.services.users.list_users",
    "كتفتيرم_سيرفيسيس_وسيرس_ينسور_وسير_سيرفيك": "ctfterm.services.users.ensure_user_service",
    "كتفتيرم_سيكوريتي_فيريفي_علم": "ctfterm.security.verify_flag",
    "كتفتيرم_سيكوريتي_هاش_علم": "ctfterm.security.hash_flag",
    "كتفتيرم_كلي_توي": "ctfterm.cli.tui",
    "كتفتيرم_كلي_سكوريبورد": "ctfterm.cli.scoreboard",
    "كتفتيرم_كلي_سوبميت": "ctfterm.cli.submit",
    "كتفتيرم_كلي_شو": "ctfterm.cli.show",
    "كتفتيرم_كلي_فيرسيون": "ctfterm.cli.version",
    "كتفتيرم_كلي_قائمة": "ctfterm.cli.list",
    "كتفتيرم_كلي_ماك_علم_هاش": "ctfterm.cli.make_flag_hash",
    "كتفتيرم_كلي_هينت": "ctfterm.cli.hint",
    "كتفتيرم_كلي_يمبورت_باك": "ctfterm.cli.import_pack",
    "كتفتيرم_كلي_ينيت": "ctfterm.cli.init",
    "كتفتيرم_موديل_إنشاء_وسير": "ctfterm.model.create_user",
    "كتفتيرم_موديل_جد_وسير": "ctfterm.model.find_user",
    "كتفتيرم_موديل_جلب_تشالينج": "ctfterm.model.get_challenge",
    "كتفتيرم_موديل_جلب_سكوريبورد": "ctfterm.model.get_scoreboard",
    "كتفتيرم_موديل_جلب_كل_تشالينجيس": "ctfterm.model.get_all_challenges",
    "كتفتيرم_موديل_جلب_كل_وسيرس": "ctfterm.model.get_all_users",
    "كتفتيرم_موديل_ريكورد_سولف": "ctfterm.model.record_solve",
    "كتفتيرم_موديل_هل_سولفيد": "ctfterm.model.is_solved",
    "كتفتيرم_موديل_وبسيرت_تشالينج": "ctfterm.model.upsert_challenge",
    "كتفتيرم_موديل_ينسور_وسير": "ctfterm.model.ensure_user",
}

CTF_TERM_CONSTS = {
    "كتفتيرم_توي_اب_CTF_تيرم_اب_CSS_PATH": "ctfterm.tui.app.CTFTermApp.CSS_PATH",
    "كتفتيرم_توي_اب_CTF_تيرم_اب_TITLE": "ctfterm.tui.app.CTFTermApp.TITLE",
    "كتفتيرم_توي_عروض_اباوت_اباوت_عرض_افتراضي_CSS": "ctfterm.tui.views.about.AboutView.DEFAULT_CSS",
    "كتفتيرم_توي_عروض_تشالينج_ديتيل_تشالينج_ديتيل_عرض_افتراضي_CSS": "ctfterm.tui.views.challenge_detail.ChallengeDetailView.DEFAULT_CSS",
    "كتفتيرم_توي_عروض_تشالينجيس_تشالينج_قائمة_عرض_افتراضي_CSS": "ctfterm.tui.views.challenges.ChallengeListView.DEFAULT_CSS",
    "كتفتيرم_توي_عروض_سكوريبورد_سكوريبورد_عرض_افتراضي_CSS": "ctfterm.tui.views.scoreboard.ScoreboardView.DEFAULT_CSS",
    "كتفتيرم_توي_عروض_هوم_هوم_عرض_افتراضي_CSS": "ctfterm.tui.views.home.HomeView.DEFAULT_CSS",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_سوبميت_ديالوج_افتراضي_CSS": "ctfterm.tui.widgets.dialogs.SubmitDialog.DEFAULT_CSS",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_كونفيرم_ديالوج_افتراضي_CSS": "ctfterm.tui.widgets.dialogs.ConfirmDialog.DEFAULT_CSS",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_هينت_ديالوج_افتراضي_CSS": "ctfterm.tui.widgets.dialogs.HintDialog.DEFAULT_CSS",
    "كتفتيرم_توي_ويدجيتس_ديالوجس_وسير_سيليكت_ديالوج_افتراضي_CSS": "ctfterm.tui.widgets.dialogs.UserSelectDialog.DEFAULT_CSS",
}

IMPORT_MODULES = ['ctfterm', 'ctfterm.cli', 'ctfterm.db', 'ctfterm.model', 'ctfterm.packs', 'ctfterm.paths', 'ctfterm.security', 'ctfterm.services.challenges', 'ctfterm.services.flags', 'ctfterm.services.scoreboard', 'ctfterm.services.users', 'ctfterm.settings', 'ctfterm.tui.app', 'ctfterm.tui.views.about', 'ctfterm.tui.views.challenge_detail', 'ctfterm.tui.views.challenges', 'ctfterm.tui.views.home', 'ctfterm.tui.views.scoreboard', 'ctfterm.tui.widgets.dialogs', 'ctfterm.tui.widgets.footer']
IMPORT_CHECK = r"(?<![\w.])(?:ctfterm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CTF_TERM_HELP = [
    "# ctf_term - مكتبة ctfterm للغة APL",
]

_CTF_TERM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ctf_term_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CTF_TERM_CONSTS:
        return CTF_TERM_CONSTS[word]
    if word in CTF_TERM_FUNCS:
        return CTF_TERM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CTF_TERM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CTF_TERM_TOKEN.sub(_ctf_term_replace, text)
