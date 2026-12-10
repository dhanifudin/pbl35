/**
 * Membuat Google Form "Survei Pelaksanaan PBL untuk Dosen" (akhir semester, Milestone 3).
 *
 * Tujuan: bahan bagi manajemen jurusan untuk memeriksa pelaksanaan PBL dari sudut pandang dosen
 * pengampu (alur, jadwal, bimbingan, penilaian, koordinasi, beban mengampu, dan dukungan jurusan).
 * Hasil dilaporkan kepada manajemen jurusan dalam bentuk gabungan.
 *
 * Versi ringkas dari survei monev dosen (monev/Survei-Monev-PBL-Dosen.md), sekitar 8 menit.
 * Kode butir pada bagian yang sebanding sama dengan survei mahasiswa (Buat-Form-Survei-PBL.gs) agar
 * hasilnya bisa dibandingkan: pernyataan pelaksanaan, manfaat, hal baik, dan hal bermasalah.
 *
 * Cara pakai: buka https://script.google.com dengan akun Polinema koordinator, buat proyek baru,
 * tempel berkas ini, jalankan buatFormSurveiPBLDosen, dan beri izin. Tautan form dan tautan edit
 * muncul di Execution log. Lihat README-Survei-PBL-Dosen.md.
 *
 * Nama konstanta dan fungsi berakhiran _DOSEN/Dosen supaya tidak bentrok dengan skrip survei mahasiswa
 * bila ditempel di proyek yang sama.
 */

const BATAS_AKHIR_SURVEI_DOSEN = 'Jumat 25 Desember 2026, pukul 23.59 WIB';
const JUDUL_FORM_SURVEI_DOSEN = 'Survei Pelaksanaan PBL untuk Dosen (Semester Gasal 2026/2027)';

const MK_DOSEN = [
  'TI Semester 3: Manajemen Proyek', 'TI Semester 3: Desain dan Pemrograman Web',
  'TI Semester 3: Basis Data Lanjut', 'TI Semester 3: Sistem Informasi Manajemen',
  'TI Semester 5: Pemrograman Mobile', 'TI Semester 5: Pembelajaran Mesin',
  'TI Semester 5: Penjaminan Mutu Perangkat Lunak',
  'SIB Semester 3: Pemrograman Web', 'SIB Semester 3: Basis Data Lanjut', 'SIB Semester 3: Desain UI/UX',
  'SIB Semester 5: Pemrograman Web Lanjut', 'SIB Semester 5: Manajemen Proyek Sistem Informasi',
  'SIB Semester 5: Penjaminan Mutu Perangkat Lunak',
];
const SETUJU_DOSEN = ['1 Sangat tidak setuju', '2 Tidak setuju', '3 Netral', '4 Setuju', '5 Sangat setuju', 'Tidak dapat menilai'];

const O_DOSEN = [
  'O1. Alur PBL dan target setiap milestone jelas bagi saya sebagai dosen pengampu.',
  'O2. SOP dan template laporan membantu mahasiswa dan saya dalam proses bimbingan.',
  'O3. Jadwal dan tenggat milestone realistis.',
  'O4. Waktu yang tersedia bagi saya untuk membimbing mahasiswa memadai.',
  'O5. Materi mata kuliah yang saya ampu mendukung pengerjaan proyek PBL.',
  'O6. Tugas dan penilaian antar-mata kuliah selaras dengan proyek dan tidak tumpang tindih.',
  'O7. Koordinasi dan arahan antar dosen pengampu berjalan konsisten.',
  'O8. Rubrik dan kriteria penilaian PBL jelas dan mudah diterapkan.',
  'O9. Penilaian terhadap kontribusi individu maupun tim dapat dilakukan secara adil.',
  'O10. Saya dapat memberikan umpan balik kepada tim secara tepat waktu.',
  'O11. Umpan balik yang saya berikan membantu tim memperbaiki proyek.',
  'O12. Fasilitas dan sumber daya (perangkat, server, data) memadai.',
];
const M3_DOSEN = [
  'Penilaian 360 membantu saya menilai kontribusi individu mahasiswa.',
  'Dokumen akhir (laporan akhir, buku manual, poster, video, slide) cukup untuk menilai capaian tim.',
  'Demo Day langsung membantu saya menilai capaian tim.',
  'Form pengumpulan dan survei mahasiswa tidak merepotkan saya sebagai dosen.',
];
const J_DOSEN = [
  'J1. Koordinator PBL memberi informasi, jadwal, dan arahan yang jelas dan tepat waktu.',
  'J2. Beban mengampu PBL (bimbingan, penilaian, rapat koordinasi) diakui dan sesuai dengan pembagian beban kerja dosen.',
  'J3. Jadwal kuliah, ruang, dan hari hadir dosen mendukung pelaksanaan bimbingan dan Demo Day PBL.',
  'J4. Ruang, perangkat, server, dan anggaran yang dibutuhkan PBL disediakan jurusan dengan memadai.',
  'J5. Masukan dosen tentang pelaksanaan PBL ditindaklanjuti oleh jurusan.',
];
const L_DOSEN = [
  'L1. PBL meningkatkan keterampilan teknis mahasiswa.',
  'L2. PBL meningkatkan kemampuan kerja sama dan komunikasi mahasiswa.',
  'L3. PBL membuat mahasiswa lebih siap menghadapi dunia kerja.',
  'L4. Secara keseluruhan saya puas dengan pelaksanaan PBL.',
  'L5. Saya setuju PBL dilanjutkan pada semester berikutnya.',
];
const G1_DOSEN = [
  'Alur dan target milestone jelas', 'SOP dan template laporan membantu', 'Waktu dan model bimbingan',
  'Keselarasan materi kelas dengan proyek', 'Rubrik dan penilaian jelas dan adil', 'Proses umpan balik kepada tim',
  'Kerja sama tim mahasiswa', 'Fasilitas dan sumber daya', 'Keterlibatan mitra atau calon pengguna',
  'Perkembangan keterampilan mahasiswa',
];
const P1_DOSEN = [
  'Kendala teknis mahasiswa (teknologi, kode, bug)', 'Waktu dan beban kerja mahasiswa',
  'Pemahaman materi oleh mahasiswa', 'Koordinasi tim mahasiswa', 'Kontribusi anggota tim tidak seimbang',
  'Kejelasan ketentuan (SOP dan rubrik)', 'Keterbatasan waktu untuk bimbingan atau umpan balik',
  'Keselarasan tugas dan penilaian antar-mata kuliah', 'Fasilitas dan sumber daya (server, data, perangkat)',
  'Mitra atau calon pengguna', 'Penggunaan AI oleh mahasiswa', 'Beban mengampu dan membimbing PBL',
];

function maksimalDosen_(n) {
  return FormApp.createCheckboxValidation().setHelpText('Pilih paling banyak ' + n + '.').requireSelectAtMost(n).build();
}

function buatFormSurveiPBLDosen() {
  const form = FormApp.create(JUDUL_FORM_SURVEI_DOSEN);
  form.setDescription(
    'Survei ini dipakai manajemen jurusan untuk memeriksa pelaksanaan PBL dari sudut pandang dosen pengampu: alur dan jadwal, bimbingan, penilaian, koordinasi antar dosen, beban mengampu, dan dukungan jurusan. ' +
    'Hasilnya menjadi bahan evaluasi dan perbaikan PBL di semester berikutnya. Sekitar 8 menit. Mohon diisi satu kali sampai ' + BATAS_AKHIR_SURVEI_DOSEN + '. Bagi dosen yang mengampu lebih dari satu kelas, jawablah berdasarkan gambaran umum seluruh kelas yang diampu.\n\n' +
    'Privasi: data disimpan anonim dan jawaban individu tidak akan ditampilkan kepada siapa pun. Alamat email hanya dipakai agar satu dosen mengisi satu kali dan untuk mengingatkan yang belum mengisi, lalu dipisahkan dari jawaban sebelum dianalisis. Hasil dilaporkan kepada manajemen jurusan hanya dalam bentuk gabungan.'
  );
  form.setCollectEmail(true);
  form.setLimitOneResponsePerUser(true);   // butuh login akun Google
  form.setAllowResponseEdits(false);
  form.setShowLinkToRespondAgain(false);
  form.setProgressBar(true);
  form.setConfirmationMessage('Terima kasih. Masukan Bapak/Ibu dipakai untuk memperbaiki pelaksanaan PBL.');
  try { form.setRequireLogin(true); } catch (e) { /* hanya tersedia di akun Workspace */ }

  // Bagian 1: persetujuan dan identitas
  form.addCheckboxItem().setTitle('C0. Persetujuan').setRequired(true)
    .setChoiceValues(['Saya telah membaca pernyataan privasi dan bersedia mengisi survei ini.']);
  form.addCheckboxItem().setTitle('I2. Program studi yang diampu').setRequired(true)
    .setChoiceValues(['Teknik Informatika (TI)', 'Sistem Informasi Bisnis (SIB)']);
  form.addCheckboxItem().setTitle('I3. Semester yang diampu').setRequired(true).setChoiceValues(['3', '5']);
  form.addCheckboxItem().setTitle('I4. Mata kuliah terintegrasi yang diampu').setRequired(true).setChoiceValues(MK_DOSEN);
  form.addTextItem().setTitle('I5. Kelas yang diampu')
    .setHelpText('Tulis semua kelas, dipisah koma. Contoh: TI-3A, TI-3B, SIB-2C').setRequired(true);
  form.addMultipleChoiceItem().setTitle('I6. Berapa semester Bapak/Ibu telah mengampu PBL sebelum semester ini?').setRequired(true)
    .setChoiceValues(['Belum pernah', '1 semester', '2 semester', '3 semester atau lebih']);

  // Bagian 2: pelaksanaan
  form.addPageBreakItem().setTitle('Pelaksanaan PBL')
    .setHelpText('Jawab berdasarkan pengalaman Bapak/Ibu semester ini.');
  form.addGridItem().setTitle('Pelaksanaan PBL (skala 1-5)').setRows(O_DOSEN).setColumns(SETUJU_DOSEN).setRequired(true);
  form.addGridItem().setTitle('Milestone 3 (Penilaian 360, dokumen akhir, dan Demo Day)')
    .setRows(M3_DOSEN).setColumns(SETUJU_DOSEN).setRequired(true);
  form.addCheckboxItem().setTitle('M1. Mata kuliah mana yang paling membantu pengerjaan proyek? (maks. 2)')
    .setChoiceValues(MK_DOSEN.concat(['Tidak ada'])).setRequired(true).setValidation(maksimalDosen_(2));
  form.addCheckboxItem().setTitle('M2. Mata kuliah mana yang paling perlu diselaraskan dengan proyek? (maks. 2)')
    .setChoiceValues(MK_DOSEN.concat(['Tidak ada'])).setRequired(true).setValidation(maksimalDosen_(2));

  // Bagian 3: dukungan jurusan dan pengelolaan
  form.addPageBreakItem().setTitle('Dukungan Jurusan dan Pengelolaan PBL')
    .setHelpText('Bagian ini untuk manajemen jurusan: apa yang sudah mendukung dan apa yang perlu diputuskan atau disediakan jurusan.');
  form.addGridItem().setTitle('Dukungan jurusan (skala 1-5)').setRows(J_DOSEN).setColumns(SETUJU_DOSEN).setRequired(true);
  form.addParagraphTextItem().setTitle('J6. Hal apa yang perlu diputuskan atau disediakan jurusan agar PBL berjalan lebih baik?')
    .setHelpText('Contoh: Jadwal bimbingan PBL diberi slot tetap di jadwal kuliah; beban mengampu PBL dihitung pada pembagian SKS. Jangan menulis nama orang.')
    .setRequired(true);

  // Bagian 4: manfaat, baik, bermasalah
  form.addPageBreakItem().setTitle('Manfaat, Hal Baik, dan Perbaikan');
  form.addGridItem().setTitle('Manfaat PBL (skala 1-5)').setRows(L_DOSEN).setColumns(SETUJU_DOSEN).setRequired(true);
  form.addCheckboxItem().setTitle('G1. Hal apa yang paling baik dari pelaksanaan PBL sejauh ini? (maks. 3)')
    .setChoiceValues(G1_DOSEN).showOtherOption(true).setRequired(true).setValidation(maksimalDosen_(3));
  form.addCheckboxItem().setTitle('P1. Hal apa yang paling bermasalah dan perlu diperbaiki? (maks. 3)')
    .setChoiceValues(P1_DOSEN).showOtherOption(true).setRequired(true).setValidation(maksimalDosen_(3));
  form.addScaleItem().setTitle('P2. Seberapa besar dampak hal tersebut terhadap kemajuan tim?')
    .setBounds(1, 5).setLabels('Tidak berdampak', 'Sangat besar').setRequired(true);
  form.addScaleItem().setTitle('P3. Bagaimana beban mengampu dan membimbing PBL dibandingkan beban kerja Bapak/Ibu yang lain?')
    .setBounds(1, 5).setLabels('Sangat ringan', 'Sangat berat').setRequired(true);
  form.addParagraphTextItem().setTitle('P4. Jelaskan hal yang paling bermasalah dan saran perbaikan konkret untuk semester berikutnya.')
    .setHelpText('Jangan menulis nama orang. Contoh: Tenggat laporan dan tugas mata kuliah sering bertabrakan; usulan: kalender milestone bersama yang dibagikan sebelum semester dimulai.')
    .setRequired(true);
  form.addParagraphTextItem().setTitle('G2. Praktik apa yang sudah berjalan baik dan sebaiknya dipertahankan? (opsional)')
    .setHelpText('Contoh: Sesi tinjau proyek 15 menit per tim sangat membantu tim yang tertinggal. Kosongkan bila tidak ada.');

  Logger.log('Form peserta : ' + form.getPublishedUrl());
  Logger.log('Form edit    : ' + form.getEditUrl());
}
