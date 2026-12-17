import re

with open("web/index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add JSZip CDN script if not present
if "jszip.min.js" not in content:
    content = content.replace(
        '<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>',
        '<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>\n  <script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>'
    )
    print("Added JSZip CDN")

# 2. Add "Download All (RAR)" and "2nd Semester" buttons in action header
old_buttons = '''            <button onclick="expireAllMemberships()" class="px-3.5 py-2 rounded-xl bg-rose-600 hover:bg-rose-700 text-white font-bold text-xs shadow transition flex items-center justify-center gap-1.5 whitespace-nowrap" title="Expire all memberships & disable all QRs without deleting QR data">
              <i class="fa-solid fa-ban"></i> Expire All
            </button>
            <button onclick="activateAllMemberships()" class="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs shadow transition flex items-center justify-center gap-1.5 whitespace-nowrap" title="Activate all memberships">
              <i class="fa-solid fa-check-double"></i> Activate All
            </button>'''

new_buttons = '''            <button onclick="expireAllMemberships()" class="px-3.5 py-2 rounded-xl bg-rose-600 hover:bg-rose-700 text-white font-bold text-xs shadow transition flex items-center justify-center gap-1.5 whitespace-nowrap" title="Expire all memberships & disable all QRs without deleting QR data">
              <i class="fa-solid fa-ban"></i> Expire All
            </button>
            <button onclick="activateAllMemberships()" class="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs shadow transition flex items-center justify-center gap-1.5 whitespace-nowrap" title="Activate all memberships">
              <i class="fa-solid fa-check-double"></i> Activate All
            </button>
            <button onclick="promptDownloadAllIds()" class="px-3.5 py-2 rounded-xl bg-pup-gold hover:bg-yellow-500 text-black font-bold text-xs shadow transition flex items-center justify-center gap-1.5 whitespace-nowrap" title="Download all student ID passes as PNG in RAR">
              <i class="fa-solid fa-file-zipper"></i> Download All (RAR)
            </button>
            <button onclick="convertToSecondSemester()" class="px-3.5 py-2 rounded-xl bg-purple-600 hover:bg-purple-700 text-white font-bold text-xs shadow transition flex items-center justify-center gap-1.5 whitespace-nowrap" title="Convert all student cards to 2nd Semester">
              <i class="fa-solid fa-calendar-days"></i> 2nd Semester
            </button>'''

if old_buttons in content:
    content = content.replace(old_buttons, new_buttons)
    print("Added action buttons")
else:
    print("Warning: old_buttons not found")

# 3. Add #modal-download-all before member pass modal
modal_html = '''  <!-- ==================== DOWNLOAD ALL IDS MODAL ==================== -->
  <div id="modal-download-all" class="fixed inset-0 z-50 hidden bg-slate-900/80 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-white dark:bg-[#1A1A1A] max-w-md w-full rounded-3xl p-6 shadow-2xl border border-slate-200 dark:border-neutral-800 space-y-5 text-center">
      <div class="flex justify-between items-center border-b border-slate-200 dark:border-neutral-800 pb-3">
        <h3 class="font-bold text-lg text-black dark:text-white flex items-center gap-2">
          <i class="fa-solid fa-file-zipper text-pup-gold"></i> Download All Student IDs (PNG in RAR)
        </h3>
        <button onclick="closeModal('modal-download-all')" class="w-8 h-8 rounded-full bg-white dark:bg-[#1A1A1A] text-slate-500 dark:text-slate-400 flex items-center justify-center hover:bg-slate-200 transition">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <div class="py-4 space-y-3">
        <div class="w-16 h-16 mx-auto rounded-2xl bg-pup-gold/20 text-pup-gold flex items-center justify-center text-2xl font-bold">
          <i class="fa-solid fa-id-card"></i>
        </div>
        <p id="download-all-count" class="text-base font-extrabold text-slate-800 dark:text-slate-200">There are total of 0 students currently</p>
        <p class="text-xs text-slate-500 dark:text-slate-400">All member passes will be rendered in high-resolution PNG format and packaged into a `.rar` archive.</p>

        <div id="download-all-progress" class="hidden space-y-2 pt-2">
          <div class="w-full bg-slate-200 dark:bg-neutral-800 rounded-full h-3 overflow-hidden">
            <div id="download-all-progress-bar" class="bg-pup-gold h-3 rounded-full transition-all duration-200" style="width: 0%"></div>
          </div>
          <p id="download-all-progress-text" class="text-xs font-mono text-slate-600 dark:text-slate-400">Preparing export...</p>
        </div>
      </div>

      <div id="download-all-btn" class="flex justify-end gap-2 border-t border-slate-200 dark:border-neutral-800 pt-4">
        <button type="button" onclick="closeModal('modal-download-all')" class="px-4 py-2.5 rounded-xl text-slate-600 dark:text-slate-400 bg-white dark:bg-[#1A1A1A] font-bold text-xs hover:bg-slate-100 transition">Cancel</button>
        <button type="button" onclick="startDownloadAllRar()" class="px-5 py-2.5 rounded-xl bg-pup-gold hover:bg-yellow-500 text-black font-extrabold text-xs shadow-md transition flex items-center gap-2">
          <i class="fa-solid fa-download"></i> Download All as RAR (.rar)
        </button>
      </div>
    </div>
  </div>'''

if "modal-download-all" not in content:
    content = content.replace(
        '  <!-- ==================== MEMBER PASS ID CARD VIEW MODAL ==================== -->',
        modal_html + '\n\n  <!-- ==================== MEMBER PASS ID CARD VIEW MODAL ==================== -->'
    )
    print("Added download all modal HTML")

# 4. Add JS functions: promptDownloadAllIds, startDownloadAllRar, convertToSecondSemester and expose them in window
js_functions = '''
    function promptDownloadAllIds() {
      const students = window.appState.students || [];
      const studentCount = students.length;
      if (studentCount === 0) {
        return alert("There are no student records found.");
      }
      document.getElementById('download-all-count').innerText = `There are total of ${studentCount} students currently`;
      document.getElementById('download-all-progress').classList.add('hidden');
      document.getElementById('download-all-progress-bar').style.width = '0%';
      document.getElementById('download-all-btn').classList.remove('hidden');
      openModal('modal-download-all');
    }

    async function startDownloadAllRar() {
      const students = window.appState.students || [];
      if (students.length === 0) return;

      const btn = document.getElementById('download-all-btn');
      const progressDiv = document.getElementById('download-all-progress');
      const progressBar = document.getElementById('download-all-progress-bar');
      const progressText = document.getElementById('download-all-progress-text');

      btn.classList.add('hidden');
      progressDiv.classList.remove('hidden');

      const zip = new JSZip();
      const card = document.getElementById('printable-id-card');

      if (!qrGenerator) {
        const canvas = document.getElementById('pass-card-qr');
        qrGenerator = new QRious({
          element: canvas,
          size: 200,
          foreground: '#000000',
          background: '#FFFFFF',
          level: 'H'
        });
      }

      for (let i = 0; i < students.length; i++) {
        const s = students[i];
        const rawId = s.studentId || s.docId;
        const name = s.fullName || 'Student';
        const sem = s.activeSemester || '2026-2027 | 1st Semester';
        const dept = s.department || 'BSBA - Marketing Management';

        document.getElementById('pass-card-name').innerText = name;
        document.getElementById('pass-card-id').innerText = rawId;
        document.getElementById('pass-card-dept').innerText = dept;
        document.getElementById('pass-card-sem').innerText = sem;

        const badgeEl = document.getElementById('pass-card-badge');
        const isPaidAndActive = s.isMembershipPaid && !s.isExpired && s.membershipStatus !== 'EXPIRED';
        if (isPaidAndActive) {
          badgeEl.className = "id-pass-badge";
          badgeEl.innerHTML = `<span id="pass-card-sem">${sem}</span> • VALID MEMBER`;
        } else {
          badgeEl.className = "id-pass-badge pending";
          badgeEl.innerHTML = `<span id="pass-card-sem">${sem}</span> • PENDING DUES`;
        }

        qrGenerator.value = JSON.stringify({ studentId: rawId });

        const origTransform = card.style.transform;
        const origMargin = card.style.margin;
        card.style.transform = 'scale(1)';
        card.style.margin = '0';
        card.style.width = '1013px';
        card.style.height = '638px';

        try {
          const canvas = await html2canvas(card, {
            scale: 2,
            useCORS: true,
            width: 1013,
            height: 638,
            backgroundColor: '#ffffff'
          });

          const dataUrl = canvas.toDataURL('image/png', 1.0);
          const blob = dataURLtoBlob(dataUrl);

          const filename = formatFilename(name, rawId, sem) + '.png';
          zip.file(filename, blob);
        } catch (err) {
          console.error("Error rendering ID for " + name, err);
        } finally {
          card.style.transform = origTransform;
          card.style.margin = origMargin;
          card.style.width = '';
          card.style.height = '';
          if (typeof resizeIdPass === 'function') resizeIdPass();
        }

        const pct = Math.round(((i + 1) / students.length) * 100);
        progressBar.style.width = pct + '%';
        progressText.innerText = `Generating ID ${i + 1} of ${students.length} (${pct}%)`;

        if (i % 5 === 0) {
          await new Promise(r => setTimeout(r, 10));
        }
      }

      progressText.innerText = "Compressing into archive (.rar)...";

      try {
        const content = await zip.generateAsync({ type: "blob" });
        const link = document.createElement('a');
        link.href = URL.createObjectURL(content);
        link.download = `jmap_student_id_passes_${Date.now()}.rar`;
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);

        setTimeout(() => {
          closeModal('modal-download-all');
        }, 1000);
      } catch (err) {
        console.error("Error generating RAR archive:", err);
        alert("Failed to generate archive: " + err.message);
      } finally {
        btn.classList.remove('hidden');
        progressDiv.classList.add('hidden');
      }
    }

    async function convertToSecondSemester() {
      const students = window.appState.students || [];
      if (students.length === 0) {
        return alert("No student records found.");
      }

      if (!confirm(`Are you sure you want to convert all ${students.length} student records to the 2nd Semester (e.g. 2026-2027 | 2nd Semester)?`)) {
        return;
      }

      try {
        const { doc, setDoc } = await import("https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js");
        let count = 0;
        for (const s of students) {
          if (s.docId) {
            let currentSem = s.activeSemester || "2026-2027 | 1st Semester";
            let yearPart = currentSem.split('|')[0].trim();
            if (!yearPart || yearPart.length < 4) yearPart = "2026-2027";
            const newSem = `${yearPart} | 2nd Semester`;

            await setDoc(doc(window.db, "students", s.docId), {
              activeSemester: newSem,
              updatedAt: Date.now()
            }, { merge: true });
            count++;
          }
        }
        alert(`Successfully converted all ${count} student ID cards to 2nd Semester!`);
      } catch (err) {
        console.error("Error converting semesters:", err);
        alert("Failed to update semesters: " + err.message);
      }
    }
'''

if "promptDownloadAllIds" not in content:
    content = content.replace(
        '    window.switchLoginMode = switchLoginMode;',
        js_functions + '\n    window.promptDownloadAllIds = promptDownloadAllIds;\n    window.startDownloadAllRar = startDownloadAllRar;\n    window.convertToSecondSemester = convertToSecondSemester;\n    window.switchLoginMode = switchLoginMode;'
    )
    print("Added JavaScript functions and window exports")

with open("web/index.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Updated web/index.html successfully")
