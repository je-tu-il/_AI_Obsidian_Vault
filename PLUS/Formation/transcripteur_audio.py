# -*- coding: utf-8 -*-
"""
Transcripteur Audio & Vidéo IA — Interface Graphique Moderne (CustomTkinter)
Exécution 100% Souveraine & Locale avec Faster-Whisper et FFmpeg.
Emplacement : E:\\Reste\\transcripteur_audio.py
"""

import os
import sys
import time
import queue
import threading
import subprocess
from pathlib import Path
import numpy as np
import customtkinter as ctk
from tkinter import filedialog, messagebox

# Configuration CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

MEDIA_EXTS = {
    ".mp4", ".mp3", ".mkv", ".mov", ".wav", ".m4a", 
    ".webm", ".avi", ".flac", ".ogg", ".wma", ".aac"
}

def format_time(seconds: float) -> str:
    if seconds < 0 or seconds is None:
        return "00:00"
    m = int(seconds // 60)
    s = int(seconds % 60)
    return f"{m:02d}:{s:02d}"

def decode_audio_ffmpeg(media_path: Path) -> np.ndarray:
    """Extrait l'audio en float32 16kHz mono via ffmpeg sans fichier temporaire."""
    cmd = [
        "ffmpeg", "-v", "error",
        "-i", str(media_path),
        "-f", "s16le",
        "-ac", "1",
        "-ar", "16000",
        "-"
    ]
    raw = subprocess.check_output(cmd)
    return np.frombuffer(raw, np.int16).flatten().astype(np.float32) / 32768.0

class TranscriptionApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("🎙️ Transcripteur Audio & Vidéo IA — Faster-Whisper Local")
        self.geometry("980x760")
        self.minsize(850, 650)

        # Variables d'état
        self.selected_dir = ""
        self.files_list = []  # Liste des tuples (Path, size_mb, status)
        self.is_running = False
        self.stop_requested = False
        self.whisper_model = None
        self.current_model_name = ""
        self.transcription_thread = None

        self._build_ui()

    def _build_ui(self):
        # Grille principale
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)  # La zone centrale s'étend

        # -------------------------------------------------------------
        # 1. HEADER
        # -------------------------------------------------------------
        header_frame = ctk.CTkFrame(self, corner_radius=10, fg_color="#0f172a")
        header_frame.grid(row=0, column=0, padx=16, pady=(16, 8), sticky="ew")
        header_frame.grid_columnconfigure(0, weight=1)

        title_label = ctk.CTkLabel(
            header_frame,
            text="🎙️ Transcripteur Vocal & Vidéo IA (Souverain & Hors-Ligne)",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#38bdf8"
        )
        title_label.grid(row=0, column=0, padx=16, pady=(12, 2), sticky="w")

        subtitle_label = ctk.CTkLabel(
            header_frame,
            text="Transcription automatique ultra-rapide (~12x temps réel) • Sauvegarde directe en .txt • 100% Local (0€ Cloud)",
            font=ctk.CTkFont(size=12),
            text_color="#94a3b8"
        )
        subtitle_label.grid(row=1, column=0, padx=16, pady=(0, 12), sticky="w")

        # -------------------------------------------------------------
        # 2. SÉLECTION DU DOSSIER & OPTIONS
        # -------------------------------------------------------------
        config_frame = ctk.CTkFrame(self, corner_radius=10)
        config_frame.grid(row=1, column=0, padx=16, pady=8, sticky="ew")
        config_frame.grid_columnconfigure(1, weight=1)

        # Ligne Répertoire
        lbl_folder = ctk.CTkLabel(config_frame, text="📁 Dossier Source :", font=ctk.CTkFont(weight="bold"))
        lbl_folder.grid(row=0, column=0, padx=12, pady=10, sticky="w")

        self.entry_dir = ctk.CTkEntry(config_frame, placeholder_text="Sélectionnez un dossier contenant vos vidéos ou audios...")
        self.entry_dir.grid(row=0, column=1, padx=8, pady=10, sticky="ew")

        btn_browse = ctk.CTkButton(
            config_frame,
            text="Parcourir...",
            width=110,
            command=self.browse_folder,
            fg_color="#0284c7",
            hover_color="#0369a1"
        )
        btn_browse.grid(row=0, column=2, padx=12, pady=10)

        # Ligne Options & Modèle IA
        options_subframe = ctk.CTkFrame(config_frame, fg_color="transparent")
        options_subframe.grid(row=1, column=0, columnspan=3, padx=12, pady=(0, 10), sticky="ew")

        # Checkboxes
        self.var_recursive = ctk.BooleanVar(value=True)
        chk_rec = ctk.CTkCheckBox(options_subframe, text="Inclure les sous-dossiers", variable=self.var_recursive, command=self.refresh_file_list)
        chk_rec.pack(side="left", padx=(0, 16))

        self.var_skip_existing = ctk.BooleanVar(value=True)
        chk_skip = ctk.CTkCheckBox(options_subframe, text="Ignorer si .txt déjà existant", variable=self.var_skip_existing, command=self.refresh_file_list)
        chk_skip.pack(side="left", padx=16)

        # Sélecteur Modèle Whisper
        lbl_model = ctk.CTkLabel(options_subframe, text="Modèle Whisper :", font=ctk.CTkFont(weight="bold"))
        lbl_model.pack(side="left", padx=(20, 6))

        self.combo_model = ctk.CTkComboBox(
            options_subframe,
            values=["base (Recommandé - Équilibré)", "tiny (Ultra rapide)", "small (Haute précision)", "medium (Qualité studio)"],
            width=210
        )
        self.combo_model.set("base (Recommandé - Équilibré)")
        self.combo_model.pack(side="left", padx=6)

        # Sélecteur Langue
        lbl_lang = ctk.CTkLabel(options_subframe, text="Langue :", font=ctk.CTkFont(weight="bold"))
        lbl_lang.pack(side="left", padx=(16, 6))

        self.combo_lang = ctk.CTkComboBox(
            options_subframe,
            values=["fr (Français)", "auto (Détection auto)", "en (Anglais)"],
            width=140
        )
        self.combo_lang.set("fr (Français)")
        self.combo_lang.pack(side="left", padx=6)

        # -------------------------------------------------------------
        # 3. ZONE CENTRALE : SPLIT FICHIERS DÉTECTÉS & LOG EN DIRECT
        # -------------------------------------------------------------
        middle_frame = ctk.CTkFrame(self, corner_radius=10)
        middle_frame.grid(row=2, column=0, padx=16, pady=8, sticky="nsew")
        middle_frame.grid_columnconfigure(0, weight=1)
        middle_frame.grid_columnconfigure(1, weight=1)
        middle_frame.grid_rowconfigure(1, weight=1)

        # Colonne Gauche : Liste des Fichiers
        lbl_list_title = ctk.CTkLabel(middle_frame, text="📋 Fichiers Détectés", font=ctk.CTkFont(size=14, weight="bold"))
        lbl_list_title.grid(row=0, column=0, padx=12, pady=(10, 4), sticky="w")

        self.summary_files_label = ctk.CTkLabel(middle_frame, text="0 fichier détecté", text_color="#94a3b8", font=ctk.CTkFont(size=12))
        self.summary_files_label.grid(row=0, column=0, padx=12, pady=(10, 4), sticky="e")

        self.files_textbox = ctk.CTkTextbox(middle_frame, font=ctk.CTkFont(family="Consolas", size=11), wrap="none")
        self.files_textbox.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")
        self.files_textbox.configure(state="disabled")

        # Colonne Droite : Transcription en Direct
        lbl_log_title = ctk.CTkLabel(middle_frame, text="⚡ Décodage & Texte en Direct", font=ctk.CTkFont(size=14, weight="bold"))
        lbl_log_title.grid(row=0, column=1, padx=12, pady=(10, 4), sticky="w")

        self.btn_open_folder = ctk.CTkButton(
            middle_frame,
            text="📂 Ouvrir Dossier",
            width=110,
            height=24,
            command=self.open_current_folder,
            fg_color="#334155",
            hover_color="#475569"
        )
        self.btn_open_folder.grid(row=0, column=1, padx=12, pady=(10, 4), sticky="e")

        self.live_textbox = ctk.CTkTextbox(middle_frame, font=ctk.CTkFont(family="Segoe UI", size=12), wrap="word")
        self.live_textbox.grid(row=1, column=1, padx=10, pady=(0, 10), sticky="nsew")

        # -------------------------------------------------------------
        # 4. BAS : PROGRESSION, STATS & BOUTONS D'ACTION
        # -------------------------------------------------------------
        bottom_frame = ctk.CTkFrame(self, corner_radius=10, fg_color="#0f172a")
        bottom_frame.grid(row=3, column=0, padx=16, pady=(8, 16), sticky="ew")
        bottom_frame.grid_columnconfigure(0, weight=1)

        # Barres de progression et métriques
        prog_top_row = ctk.CTkFrame(bottom_frame, fg_color="transparent")
        prog_top_row.grid(row=0, column=0, padx=16, pady=(12, 4), sticky="ew")
        prog_top_row.grid_columnconfigure(0, weight=1)

        self.lbl_progress_status = ctk.CTkLabel(
            prog_top_row,
            text="Prêt. Choisissez un dossier et cliquez sur « Démarrer la Transcription ».",
            font=ctk.CTkFont(weight="bold"),
            text_color="#cbd5e1"
        )
        self.lbl_progress_status.grid(row=0, column=0, sticky="w")

        self.lbl_stats = ctk.CTkLabel(
            prog_top_row,
            text="Progression : 0% | Vitesse : -- | Temps restant : --",
            font=ctk.CTkFont(size=12),
            text_color="#38bdf8"
        )
        self.lbl_stats.grid(row=0, column=1, sticky="e")

        self.progress_bar = ctk.CTkProgressBar(bottom_frame, height=12)
        self.progress_bar.grid(row=1, column=0, padx=16, pady=6, sticky="ew")
        self.progress_bar.set(0.0)

        # Boutons de commande
        btn_action_frame = ctk.CTkFrame(bottom_frame, fg_color="transparent")
        btn_action_frame.grid(row=2, column=0, padx=16, pady=(8, 14), sticky="ew")

        self.btn_start = ctk.CTkButton(
            btn_action_frame,
            text="🚀 Démarrer la Transcription",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            fg_color="#059669",
            hover_color="#047857",
            command=self.start_transcription
        )
        self.btn_start.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.btn_stop = ctk.CTkButton(
            btn_action_frame,
            text="⏹️ Arrêter",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            width=140,
            fg_color="#dc2626",
            hover_color="#b91c1c",
            command=self.stop_transcription,
            state="disabled"
        )
        self.btn_stop.pack(side="right")

    # -------------------------------------------------------------
    # LOGIQUE DE DÉTECTION DES FICHIERS
    # -------------------------------------------------------------
    def browse_folder(self):
        folder = filedialog.askdirectory(title="Choisir le dossier contenant les fichiers audio/vidéo")
        if folder:
            self.selected_dir = folder
            self.entry_dir.delete(0, "end")
            self.entry_dir.insert(0, folder)
            self.refresh_file_list()

    def refresh_file_list(self):
        folder_str = self.entry_dir.get().strip()
        if not folder_str or not os.path.exists(folder_str):
            return

        self.selected_dir = folder_str
        folder = Path(folder_str)
        recursive = self.var_recursive.get()
        skip_existing = self.var_skip_existing.get()

        all_media = []
        if recursive:
            for root_dir, _, filenames in os.walk(folder):
                for f in filenames:
                    ext = os.path.splitext(f)[1].lower()
                    if ext in MEDIA_EXTS:
                        all_media.append(Path(root_dir) / f)
        else:
            for item in folder.iterdir():
                if item.is_file() and item.suffix.lower() in MEDIA_EXTS:
                    all_media.append(item)

        self.files_list = []
        total_size_mb = 0.0
        pending_count = 0
        done_count = 0

        for p in all_media:
            sz_mb = p.stat().st_size / (1024 * 1024)
            total_size_mb += sz_mb
            txt_path = p.with_suffix(".txt")

            if skip_existing and txt_path.exists() and txt_path.stat().st_size > 100:
                status = "DÉJÀ FAIT"
                done_count += 1
            else:
                status = "EN ATTENTE"
                pending_count += 1

            self.files_list.append((p, sz_mb, status))

        # Mise à jour du texte récapitulatif
        summary = f"Total : {len(all_media)} fichiers ({total_size_mb:.1f} Mo) | À transcrire : {pending_count} | Déjà faits : {done_count}"
        self.summary_files_label.configure(text=summary)

        # Affichage dans la zone de texte
        self.files_textbox.configure(state="normal")
        self.files_textbox.delete("1.0", "end")

        if not self.files_list:
            self.files_textbox.insert("end", "Aucun fichier audio ou vidéo trouvé dans ce répertoire.")
        else:
            for idx, (p, sz, st) in enumerate(self.files_list, 1):
                icon = "✅" if st == "DÉJÀ FAIT" else "⏳"
                rel_name = p.name if not recursive else str(p.relative_to(folder))
                self.files_textbox.insert("end", f"[{idx:03d}] {icon} [{st:<10}] {sz:>6.1f} Mo - {rel_name}\n")

        self.files_textbox.configure(state="disabled")

    def open_current_folder(self):
        folder_str = self.entry_dir.get().strip()
        if folder_str and os.path.exists(folder_str):
            os.startfile(folder_str)

    def append_log(self, text: str, auto_scroll: bool = True):
        self.live_textbox.insert("end", text)
        if auto_scroll:
            self.live_textbox.see("end")

    # -------------------------------------------------------------
    # GESTION DU THREAD DE TRANSCRIPTION
    # -------------------------------------------------------------
    def start_transcription(self):
        folder_str = self.entry_dir.get().strip()
        if not folder_str or not os.path.exists(folder_str):
            messagebox.showwarning("Attention", "Veuillez d'abord choisir un dossier valide contenant des fichiers audio/vidéo.")
            return

        self.refresh_file_list()
        pending_files = [f for f in self.files_list if f[2] == "EN ATTENTE"]

        if not pending_files:
            messagebox.showinfo("Information", "Tous les fichiers trouvés sont déjà transcrits (.txt existants) !")
            return

        # Verrouillage interface
        self.is_running = True
        self.stop_requested = False
        self.btn_start.configure(state="disabled")
        self.btn_stop.configure(state="normal")
        self.entry_dir.configure(state="disabled")

        # Lancement thread
        self.transcription_thread = threading.Thread(
            target=self._worker_loop,
            args=(pending_files,),
            daemon=True
        )
        self.transcription_thread.start()

    def stop_transcription(self):
        if self.is_running:
            self.stop_requested = True
            self.lbl_progress_status.configure(text="Arrêt demandé... En attente de la fin du segment en cours.")
            self.btn_stop.configure(state="disabled")

    def _worker_loop(self, pending_files):
        # 1. Sélection et chargement du modèle
        model_selection = self.combo_model.get().split()[0].lower()
        lang_selection = self.combo_lang.get().split()[0].lower()

        self.after(0, lambda: self.lbl_progress_status.configure(
            text=f"Chargement du modèle Faster-Whisper ({model_selection} sur CPU)..."
        ))

        try:
            from faster_whisper import WhisperModel
            if self.whisper_model is None or self.current_model_name != model_selection:
                self.whisper_model = WhisperModel(model_selection, device="cpu", compute_type="int8", cpu_threads=4)
                self.current_model_name = model_selection
        except Exception as e:
            self.after(0, lambda err=e: messagebox.showerror("Erreur Modèle", f"Impossible de charger Faster-Whisper : {err}"))
            self.after(0, self._on_finished)
            return

        total_pending = len(pending_files)
        total_audio_sec_processed = 0.0
        start_time_all = time.time()

        for idx, (media_path, sz_mb, _) in enumerate(pending_files, 1):
            if self.stop_requested:
                break

            filename = media_path.name
            txt_path = media_path.with_suffix(".txt")

            self.after(0, lambda i=idx, n=filename, tot=total_pending: self.lbl_progress_status.configure(
                text=f"Traitement [{i}/{tot}] : {n}"
            ))
            self.after(0, lambda txt=f"\n{'='*60}\n▶ DÉBUT TRANSCRIPTION : {filename}\n{'='*60}\n": self.append_log(txt))

            # Mise à jour barre globale
            progress_ratio = (idx - 1) / total_pending
            self.after(0, lambda pr=progress_ratio: self.progress_bar.set(pr))

            t0_file = time.time()

            # Extraction audio
            try:
                audio_array = decode_audio_ffmpeg(media_path)
                audio_dur = len(audio_array) / 16000.0
            except Exception as e:
                self.after(0, lambda err=e, n=filename: self.append_log(f"❌ Erreur extraction ffmpeg sur {n} : {err}\n"))
                continue

            # Inférence Whisper
            try:
                segments, info = self.whisper_model.transcribe(
                    audio_array,
                    language=None if lang_selection == "auto" else lang_selection,
                    beam_size=1,
                    vad_filter=True,
                    vad_parameters=dict(min_silence_duration_ms=400)
                )

                lines_out = [
                    f"# TRANSCRIPTION AUDIO/VIDÉO : {filename}",
                    f"# Généré le : {time.strftime('%Y-%m-%d %H:%M:%S')} via Faster-Whisper ({model_selection})",
                    f"# Durée audio : {format_time(audio_dur)} | Langue : {info.language} ({info.language_probability:.2f})",
                    "=" * 70,
                    ""
                ]

                full_prose = []
                for seg in segments:
                    if self.stop_requested:
                        break
                    t_str = f"[{format_time(seg.start)} -> {format_time(seg.end)}]"
                    seg_text = seg.text.strip()
                    lines_out.append(f"{t_str} {seg_text}")
                    full_prose.append(seg_text)

                    # Affichage live du segment
                    self.after(0, lambda s_txt=f"{t_str} {seg_text}\n": self.append_log(s_txt))

                if not self.stop_requested:
                    lines_out.append("")
                    lines_out.append("=" * 70)
                    lines_out.append("# TEXTE INTÉGRAL EN CONTINU :")
                    lines_out.append("=" * 70)
                    lines_out.append(" ".join(full_prose))
                    lines_out.append("")

                    # Écriture du fichier .txt
                    with open(txt_path, "w", encoding="utf-8") as f_out:
                        f_out.write("\n".join(lines_out))

                    elapsed_file = time.time() - t0_file
                    speed_fac = audio_dur / max(elapsed_file, 0.1)
                    total_audio_sec_processed += audio_dur

                    self.after(0, lambda n=txt_path.name, el=elapsed_file, sp=speed_fac: self.append_log(
                        f"✅ Terminé en {el:.1f}s ({sp:.1f}x temps réel) -> Sauvegardé dans {n}\n"
                    ))

            except Exception as e:
                self.after(0, lambda err=e, n=filename: self.append_log(f"❌ Erreur Whisper sur {n} : {err}\n"))

            # Calcul des métriques globales
            elapsed_all = time.time() - start_time_all
            files_done = idx
            overall_speed = total_audio_sec_processed / max(elapsed_all, 0.1)

            # Estimation temps restant
            remaining_files = total_pending - files_done
            avg_time_per_file = elapsed_all / max(files_done, 1)
            eta_sec = remaining_files * avg_time_per_file

            stats_str = f"Progression : {int((idx/total_pending)*100)}% | Vitesse moy : {overall_speed:.1f}x | ETA : ~{format_time(eta_sec)}"
            self.after(0, lambda s=stats_str: self.lbl_stats.configure(text=s))

        # Fin de batch
        self.after(0, lambda: self.progress_bar.set(1.0))
        self.after(0, self._on_finished)

    def _on_finished(self):
        self.is_running = False
        self.btn_start.configure(state="normal")
        self.btn_stop.configure(state="disabled")
        self.entry_dir.configure(state="normal")
        self.refresh_file_list()

        if self.stop_requested:
            self.lbl_progress_status.configure(text="Arrêté par l'utilisateur.")
            messagebox.showinfo("Arrêté", "Le traitement a été interrompu avec succès.")
        else:
            self.lbl_progress_status.configure(text="✅ Transcription terminée avec succès pour tous les fichiers !")
            messagebox.showinfo("Succès", "Toutes les transcriptions sont terminées et enregistrées en fichiers .txt !")

if __name__ == "__main__":
    app = TranscriptionApp()
    app.mainloop()
