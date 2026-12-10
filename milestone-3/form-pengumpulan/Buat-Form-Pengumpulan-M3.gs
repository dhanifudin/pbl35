/**
 * Membuat Google Form "Pengumpulan Milestone 3 (Final) PBL" sesuai SOP Milestone 3
 * (milestone-3/SOP-Milestone-3-PBL.md, Bagian 5, 13, dan 14).
 *
 * Cara pakai:
 * 1. Buka https://script.google.com dengan akun Polinema koordinator, buat proyek baru.
 * 2. Tempel seluruh isi berkas ini, lalu jalankan fungsi buatFormPengumpulanM3 dan beri izin.
 * 3. Alamat form untuk peserta dan alamat edit muncul di Execution log.
 * 4. Tambahkan empat pertanyaan unggah berkas (PDF) secara manual di bagian "Berkas".
 *    Apps Script tidak bisa membuat pertanyaan unggah berkas. Langkahnya ada di
 *    README-Form-Pengumpulan-M3.md.
 *
 * Form ini tidak ditutup otomatis. Koordinator menutupnya secara manual setelah batas akhir.
 */

const BATAS_AKHIR_PENGUMPULAN = 'Jumat 25 Desember 2026, pukul 23.59 WIB';
const JUDUL_FORM_PENGUMPULAN = 'Pengumpulan Milestone 3 (Final) PBL';
const LINK_INFORMASI = 'https://drive.google.com/drive/folders/1ihojXCwWLVCHyIHmGIm5OHN0xkZ8PXPU?usp=sharing';

const KELAS_PENGUMPULAN = [
  'TI-2A', 'TI-2B', 'TI-2C', 'TI-2D', 'TI-2E', 'TI-2F', 'TI-2G', 'TI-2H', 'TI-2I',
  'TI-3A', 'TI-3B', 'TI-3C', 'TI-3D', 'TI-3E', 'TI-3F', 'TI-3G', 'TI-3H', 'TI-3I',
  'SIB-2A', 'SIB-2B', 'SIB-2C', 'SIB-2D', 'SIB-2E', 'SIB-2F', 'SIB-2G',
  'SIB-3A', 'SIB-3B', 'SIB-3C', 'SIB-3D', 'SIB-3E', 'SIB-3F', 'SIB-3G',
];

// Daftar periksa SOP Bagian 14, semuanya wajib dicentang.
const PERNYATAAN = [
  'Laporan akhir: sampul berjudul "Laporan Akhir", Lembar Status sudah dihapus, Bab 1–5 lengkap (termasuk 4.6, 5.4, dan 5.5), logbook Minggu 13–17 ada, dan lampiran sudah diperbarui.',
  'Semester 5: QA akhir ada di Bab 4. TI Semester 5: evaluasi akhir model ML ada di Lampiran F. (Untuk tim yang tidak terkait, centang juga.)',
  'Buku manual memuat semua bagian pada SOP Bagian 7 dan membahas semua fitur utama.',
  'Poster berukuran A2 tegak, PDF siap cetak, dan memuat semua isi wajib pada SOP Bagian 8.',
  'Video promosi sudah diunggah ke YouTube berstatus unlisted, bisa dibuka tanpa login, dan memuat isi wajib pada SOP Bagian 9.',
  'Slide presentasi dikumpulkan dalam satu PDF.',
  'Repositori memiliki tag milestone-3 dan README, tidak memuat rahasia (kata sandi, kunci API, berkas .env), dan bisa dibuka oleh dosen kelas Anda.',
  'Semua anggota sudah mengisi Penilaian 360 putaran kedua.',
  'Semua anggota sudah mengisi survei pelaksanaan PBL (wajib, di luar tujuh dokumen).',
  'Semua tautan sudah diuji di mode incognito. Nama berkas sesuai SOP Bagian 5 dan tiap berkas tidak lebih dari 100 MB.',
];

function buatFormPengumpulanM3() {
  const form = FormApp.create(JUDUL_FORM_PENGUMPULAN);

  form.setDescription(
    'Form ini digunakan untuk mengumpulkan dokumen akhir PBL (Milestone 3, Demo Day).\n\n' +
    '• Satu tim mengumpulkan satu paket. Form diisi oleh Ketua Tim.\n' +
    '• Batas akhir pengumpulan: ' + BATAS_AKHIR_PENGUMPULAN + '.\n' +
    '• Yang dikumpulkan: laporan akhir, buku manual, poster (A2 tegak), dan slide presentasi dalam bentuk PDF; tautan repositori kode dan tautan video promosi (YouTube unlisted). Penilaian 360 putaran kedua dan survei pelaksanaan PBL diisi tiap anggota lewat form terpisah.\n' +
    '• Aturan lengkap ada di SOP Milestone 3, di folder berikut: ' + LINK_INFORMASI + '\n' +
    '• Nama berkas: M3_<Kelas>_<NamaTim>_Laporan.pdf, _Manual.pdf, _Poster.pdf, dan _Slide.pdf.'
  );
  form.setCollectEmail(true);
  form.setAllowResponseEdits(true);        // jawaban bisa diubah sampai form ditutup
  form.setShowLinkToRespondAgain(false);
  form.setProgressBar(true);
  form.setConfirmationMessage(
    'Terima kasih. Paket Milestone 3 tim telah diterima. Jawaban dapat diubah sampai batas akhir lewat tautan "Edit jawaban".'
  );
  try { form.setRequireLogin(true); } catch (e) { /* hanya tersedia di akun Workspace */ }

  // ---- Bagian 1: identitas tim
  form.addMultipleChoiceItem().setTitle('Program Studi').setChoiceValues([
    'Teknik Informatika (TI)', 'Sistem Informasi Bisnis (SIB)']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Tingkat dan Semester').setChoiceValues([
    'Tingkat 2, Semester 3', 'Tingkat 3, Semester 5']).setRequired(true);
  form.addListItem().setTitle('Kelas').setChoiceValues(KELAS_PENGUMPULAN).setRequired(true);
  form.addTextItem().setTitle('Nama Tim').setHelpText('Sama dengan proposal dan laporan. Contoh: SIMPAN').setRequired(true);
  form.addTextItem().setTitle('Judul Produk').setHelpText('Sama dengan laporan akhir. Contoh: SIMPAN, Aplikasi Manajemen Inventaris UMKM').setRequired(true);
  form.addTextItem().setTitle('Nama Ketua Tim').setHelpText('Nama lengkap sesuai data akademik. Contoh: Budi Santoso').setRequired(true);
  form.addTextItem().setTitle('NIM Ketua Tim').setHelpText('Hanya angka, 12 digit, tanpa spasi atau tanda baca. Contoh: 244107020001').setRequired(true)
    .setValidation(FormApp.createTextValidation()
      .setHelpText('Isi 12 digit angka.')
      .requireTextMatchesPattern('^\\d{12}$')
      .build());

  // ---- Bagian 2: tautan
  form.addPageBreakItem().setTitle('Tautan')
    .setHelpText('Semua tautan harus bisa dibuka tanpa login. Uji di mode incognito sebelum mengirim.');
  form.addTextItem().setTitle('Tautan repositori kode (Git)')
    .setHelpText('Repositori dengan tag milestone-3. Cantumkan tautan yang menuju repositori atau tag tersebut. Contoh: https://github.com/nama-tim/simpan atau https://github.com/nama-tim/simpan/releases/tag/milestone-3')
    .setRequired(true)
    .setValidation(FormApp.createTextValidation()
      .setHelpText('Isi tautan yang diawali http:// atau https://.')
      .requireTextIsUrl()
      .build());
  form.addTextItem().setTitle('Tautan video promosi (YouTube unlisted)')
    .setHelpText('Video berstatus unlisted, bisa dibuka tanpa login, dan tidak berstatus privat. Contoh: https://youtu.be/AbCdEfGhIjK')
    .setRequired(true)
    .setValidation(FormApp.createTextValidation()
      .setHelpText('Isi tautan YouTube (youtube.com atau youtu.be).')
      .requireTextMatchesPattern('^https?://(www\\.|m\\.)?(youtube\\.com|youtu\\.be)/.+')
      .build());

  // ---- Bagian 3: berkas (empat pertanyaan unggah berkas ditambahkan manual di bagian ini)
  form.addPageBreakItem().setTitle('Berkas')
    .setHelpText('Unggah empat berkas PDF: laporan akhir, buku manual, poster (A2 tegak), dan slide presentasi. ' +
                 'Nama berkas: M3_<Kelas>_<NamaTim>_Laporan.pdf, _Manual.pdf, _Poster.pdf, dan _Slide.pdf. ' +
                 'Tiap berkas paling besar 100 MB. Berkas yang lebih besar dikompres, atau tautkan sesuai SOP Milestone 2 Bagian 13 ' +
                 'dan tulis tautannya di catatan di bawah.');
  form.addCheckboxItem().setTitle('Pernyataan kelengkapan')
    .setHelpText('Centang semua pernyataan.')
    .setChoiceValues(PERNYATAAN).setRequired(true)
    .setValidation(FormApp.createCheckboxValidation()
      .setHelpText('Semua pernyataan harus dicentang.')
      .requireSelectExactly(PERNYATAAN.length)
      .build());
  form.addParagraphTextItem().setTitle('Catatan tambahan (opsional)')
    .setHelpText('Tautan berkas yang terlalu besar, kendala, atau informasi untuk koordinator. Contoh: Poster berukuran 120 MB, tautan Google Drive: https://drive.google.com/... (akses siapa saja dengan tautan). Kosongkan bila tidak ada.');

  Logger.log('Form peserta : ' + form.getPublishedUrl());
  Logger.log('Form edit    : ' + form.getEditUrl());
  Logger.log('Langkah berikutnya: tambahkan empat pertanyaan unggah berkas PDF di bagian "Berkas" (lihat README).');
}
