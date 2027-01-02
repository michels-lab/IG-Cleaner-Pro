"""GRANADA: English runtime messages without breaking legacy app data / IG locale selectors."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DESKTOP = ROOT / "desktop" / "ig_cleaner_pro_v120_27_synced_companion.html"
LAUNCHER = ROOT / "tools" / "ig_cleaner_desktop.py"


class GranadaRuntimeLanguageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ui = DESKTOP.read_text(encoding="utf-8")
        cls.launcher = LAUNCHER.read_text(encoding="utf-8")

    def test_visible_dashboard_and_recent_activity_use_english(self):
        for phrase in (
            "reviewed this session", "protected this session", "resolved this session",
            "relationship changed", "requested this session", "requested in last 7 days",
            "Recorded profile-open requests", "requested today",
            "PRIORITY ACTIVITY", "LAST ACTION", "No saved actions in this section.",
            "High pace: consider pausing", "Not enough activity to estimate.",
            "All clear", "No significant inconsistencies were found",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.ui)
        for obsolete in (
            "<span>verificados sesión</span>", "<span>protegidos sesión</span>",
            "ACTIVIDAD PRIORITARIA", "ÚLTIMA ACCIÓN", "Sin acciones guardadas en esta sección.",
            "Ritmo alto: mejor haz pausa", "<b>Sin huecos obvios.</b>",
        ):
            with self.subTest(obsolete=obsolete):
                self.assertNotIn(obsolete, self.ui)

    def test_batch_confirmation_and_evidence_labels_are_translated(self):
        for phrase in (
            "Saved batch of ${rows.length} profiles.", "<b>Batch quality:</b>",
            "<b>Why opened:</b>", "<h4>Evidence precision audit</h4>",
            "<strong>Critical priority</strong>",
            "<strong>Previously reviewed</strong>",
            "<strong>No critical priority</strong>",
            "Pending requests review", "Mutual followers review", "Non-followback review",
            "Pending Double Check · second review",
            "Review the profiles and return here to confirm.",
        ):
            self.assertIn(phrase, self.ui)
        for obsolete in ("<b>Calidad de la tanda:</b>", "<b>Por qué abrió:</b>",
                         "<strong>Prioridad crítica real</strong>",
                         "Revisión de pending requests"):
            self.assertNotIn(obsolete, self.ui)

    def test_legacy_storage_identifiers_and_instagram_locale_recognition_remain(self):
        # Existing snapshots have stored these exact historical names; do not translate them.
        for token in (
            "steps.find(s=>s.status==='pendiente'",
            "status:p.length?'pendiente':'vacío'",
            "i.module==='Seguidores que sigo'",
            "esc(s.status==='pendiente'?'Pending'",
        ):
            self.assertIn(token, self.ui)
        self.assertIn("Instagram", self.ui)
        self.assertIn("pendingRequestsRaw", self.ui)
        self.assertIn("reviewedMeta", self.ui)
        self.assertIn("protectedSet", self.ui)

    def test_shared_runtime_parity_without_rewriting_saved_state(self):
        for path in (ROOT / "index.html",
                     ROOT / "android/app/src/main/assets/ig_cleaner_workspace.html"):
            ui = path.read_text(encoding="utf-8")
            for phrase in (
                "reviewed this session", "protected this session",
                "PRIORITY ACTIVITY", "No saved actions in this section.",
                "Pending requests review", "Review the profiles and return here to confirm.",
                "No obvious gaps.", "Your review progress is still limited.",
                "Use the pending and unreviewed selection controls",
            ):
                self.assertIn(phrase, ui, f"{path}: {phrase}")
            for obsolete in ("<span>verificados sesión</span>",
                             "ACTIVIDAD PRIORITARIA", "Sin acciones guardadas en esta sección."):
                self.assertNotIn(obsolete, ui, f"{path}: {obsolete}")
            for stable in ("pendingRequestsRaw", "reviewedMeta", "protectedSet"):
                self.assertIn(stable, ui)

    def test_focus_recovery_account_fences_use_english(self):
        for path in (ROOT / "index.html", DESKTOP):
            ui = path.read_text(encoding="utf-8")
            for phrase in (
                "The account or batch changed while saving. No browser tabs were requested.",
                "Could not save recovery. No browser tabs were requested.",
                "The account or profiles changed during recovery. No browser tabs were requested.",
                "The account or batch changed. Nothing was cancelled.",
            ):
                self.assertIn(phrase, ui)
            for obsolete in (
                "La cuenta o la tanda cambió durante el guardado. No solicité pestañas.",
                "No se pudo guardar la recuperación. Ninguna pestaña fue solicitada.",
                "La cuenta o los perfiles cambiaron durante la recuperación. No solicité pestañas.",
                "La cuenta o la tanda cambió; no cancelé nada.",
            ):
                self.assertNotIn(obsolete, ui)

    def test_native_history_labels_and_unknown_semantics(self):
        panel = (ROOT / "tools/automation_activity_ui.py").read_text(encoding="utf-8")
        for label in ("This session", "Last 7 days", "Refresh statistics",
                      "Robot status unknown", "PARTIAL history:",
                      "Combined counts are lower bounds",
                      "Unknown values appear as —, never as 0.",
                      "Verified robot only", "Action history · this account",
                      "data-history-partial", "aria-live"):
            self.assertIn(label, panel)
        for stable in ("'legacy_unknown'", "'no_action'", "'verified'",
                       "registrySignature(ctx)", "isCurrentScope(ctx,account)",
                       "journalRequest?.abort()"):
            self.assertIn(stable, panel)

    def test_windows_launcher_errors_are_english(self):
        for phrase in (
            "The bundled interface is incomplete.",
            "The installed executable is missing the Insta Cleaner interface.",
            "This account window is already open. Choose the other available window at startup.",
            "The Chrome controller was not packaged with this app.",
            "The local bridge has not been initialized.",
            "The Insta Cleaner instance could not be reserved.",
            "The executable is missing the Desktop interface.",
        ):
            self.assertIn(phrase, self.launcher)
        for obsolete in (
            "La interfaz incluida está incompleta.", "Insta Cleaner Pro ya está abierto.",
            "No se empaquetó el controlador de Chrome.",
        ):
            self.assertNotIn(obsolete, self.launcher)


if __name__ == "__main__":
    unittest.main()
