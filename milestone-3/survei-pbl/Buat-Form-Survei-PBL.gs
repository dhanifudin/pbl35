/**
 * Membuat Google Form "Survei Pelaksanaan PBL" untuk mahasiswa (wajib, SOP Milestone 3 Bagian 5).
 *
 * Versi singkat dari survei monev mahasiswa: hanya butir yang dipakai laporan monev dan indikator
 * rekomendasinya. Teks pertanyaan dan pilihan sama dengan survei sebelumnya supaya hasilnya bisa
 * dibandingkan.
 *
 * Cara pakai: buka https://script.google.com dengan akun Polinema koordinator, buat proyek baru,
 * tempel berkas ini, jalankan buatFormSurveiPBL, dan beri izin. Tautan form dan tautan edit muncul di
 * Execution log. Lihat README-Survei-PBL.md.
 */

const BATAS_AKHIR_SURVEI = 'Jumat 25 Desember 2026, pukul 23.59 WIB';
const JUDUL_FORM_SURVEI = 'Survei Pelaksanaan PBL (Semester Gasal 2026/2027)';

const KELOMPOK = [
  { label: 'TI Semester 3', kode: 'TI-2', huruf: 'ABCDEFGHI',
    mk: ['Manajemen Proyek', 'Desain dan Pemrograman Web', 'Basis Data Lanjut', 'Sistem Informasi Manajemen'] },
  { label: 'TI Semester 5', kode: 'TI-3', huruf: 'ABCDEFGHI',
    mk: ['Pemrograman Mobile', 'Pembelajaran Mesin', 'Penjaminan Mutu Perangkat Lunak'] },
  { label: 'SIB Semester 3', kode: 'SIB-2', huruf: 'ABCDEFG',
    mk: ['Pemrograman Web', 'Basis Data Lanjut', 'Desain UI/UX'] },
  { label: 'SIB Semester 5', kode: 'SIB-3', huruf: 'ABCDEFG',
    mk: ['Pemrograman Web Lanjut', 'Manajemen Proyek Sistem Informasi', 'Penjaminan Mutu Perangkat Lunak'] },
];

const SETUJU = ['1 Sangat tidak setuju / Strongly disagree', '2 Tidak setuju / Disagree', '3 Netral / Neutral',
  '4 Setuju / Agree', '5 Sangat setuju / Strongly agree', 'Tidak dapat menilai / N/A'];
const YA_TIDAK = ['Ya / Yes', 'Sebagian / Partly', 'Tidak / No', "Tidak tahu / Don't know"];
const SERING = ['1 Tidak pernah / Never', '2 Jarang / Rarely', '3 Kadang-kadang / Sometimes', '4 Sering / Often', '5 Selalu / Always'];

const PELAKSANAAN = [
  'Alur PBL dan target setiap milestone dijelaskan dengan jelas. / The PBL flow and milestone targets were explained clearly.',
  'SOP dan template laporan membantu saya memahami hal yang harus dikerjakan. / The SOP and report template help me understand what needs to be done.',
  'Jadwal dan tenggat milestone realistis. / The milestone schedule and deadlines are realistic.',
  'Bimbingan dosen memadai. / Lecturer supervision is adequate.',
  'Tugas dan penilaian antar-mata kuliah selaras dengan proyek. / Assignments and assessments across courses are aligned with the project.',
  'Rubrik dan kriteria penilaian PBL jelas. / The PBL assessment rubric and criteria are clear.',
  'Penilaian adil terhadap kontribusi masing-masing anggota tim. / Assessment is fair to each team member\'s contribution.',
  'Fasilitas dan sumber daya (perangkat, server, data) memadai. / Facilities and resources (devices, servers, data) are adequate.',
];
const MANFAAT = [
  'PBL meningkatkan keterampilan teknis saya. / PBL improves my technical skills.',
  'PBL meningkatkan kemampuan kerja sama dan komunikasi saya. / PBL improves my teamwork and communication skills.',
  'PBL membuat saya lebih siap menghadapi dunia kerja. / PBL makes me better prepared for the world of work.',
  'Secara keseluruhan saya puas dengan pelaksanaan PBL. / Overall, I am satisfied with how PBL is run.',
  'Saya setuju PBL dilanjutkan pada semester berikutnya. / I agree that PBL should continue in the following semesters.',
];
const BAIK = [
  'Pengalaman dan keterampilan baru yang saya peroleh / New experience and skills I gained',
  'SOP dan template laporan membantu / Helpful SOP and report template',
  'Kerja sama tim / Teamwork', 'Bimbingan dosen / Lecturer supervision',
  'Alur dan target milestone jelas / Clear flow and milestone targets', 'Umpan balik dosen / Lecturer feedback',
  'Materi kelas mendukung proyek / Class material supports the project',
  'Rubrik dan penilaian jelas dan adil / Clear and fair rubric and assessment',
  'Koordinasi antar dosen / Coordination among lecturers',
  'Keterlibatan mitra atau calon pengguna / Partner or prospective user involvement',
  'Fasilitas dan sumber daya / Facilities and resources', 'Belum ada yang menonjol / Nothing stands out yet',
];
const MASALAH = [
  'Waktu dan beban kerja / Time and workload',
  'Kontribusi anggota tim tidak seimbang / Unbalanced contribution among team members',
  'Arahan dan tugas antar dosen tidak terkoordinasi / Lecturers\' guidance and assignments are not coordinated',
  'Koordinasi tim / Team coordination', 'Kejelasan ketentuan (SOP dan rubrik) / Clarity of the rules (SOP and rubric)',
  'Keselarasan tugas antar-mata kuliah / Alignment of assignments across courses',
  'Fasilitas dan sumber daya (server, data, perangkat) / Facilities and resources (servers, data, devices)',
  'Pemahaman materi / Understanding of the course material', 'Kendala teknis (teknologi, kode, bug) / Technical problems (technology, code, bugs)',
  'Mitra atau calon pengguna / Partners or prospective users', 'Bimbingan atau umpan balik dosen / Lecturer supervision or feedback',
  'Penggunaan AI / Use of AI', 'Tidak jelas dosen yang menjadi rujukan tim / Unclear which lecturer the team should go to',
  'Tidak ada masalah berarti / No significant problems',
];
const KENDALA_MATERI = [
  'Tugas mata kuliah menambah beban di luar proyek / Course assignments add work outside the project',
  'Materi pendukung kurang / Not enough support material',
  'Materi terlambat dibanding kebutuhan milestone / Material comes later than milestones need it',
  'Materi kurang relevan dengan proyek / Material is not very relevant to the project',
  'Tidak ada kendala / No problems',
];

function maksimal_(n) {
  return FormApp.createCheckboxValidation().setHelpText('Pilih paling banyak ' + n + '.').requireSelectAtMost(n).build();
}

function buatFormSurveiPBL() {
  const form = FormApp.create(JUDUL_FORM_SURVEI);
  form.setDescription(
    'Survei ini WAJIB diisi setiap mahasiswa PBL, satu kali, sampai ' + BATAS_AKHIR_SURVEI + '. Waktu mengisi sekitar 5 menit.\n\n' +
    'Tujuannya memperbaiki cara PBL dijalankan, bukan menilai mahasiswa. Jawaban tidak memengaruhi nilai.\n\n' +
    'Privasi: alamat email hanya dipakai supaya satu orang mengisi satu kali dan untuk mengingatkan yang belum mengisi. ' +
    'Email dipisahkan dari jawaban sebelum dianalisis, dan hasil hanya dilaporkan dalam bentuk gabungan.'
  );
  form.setCollectEmail(true);
  form.setLimitOneResponsePerUser(true);   // butuh login akun Google
  form.setAllowResponseEdits(false);
  form.setShowLinkToRespondAgain(false);
  form.setProgressBar(true);
  form.setConfirmationMessage('Terima kasih sudah mengisi. Masukan Anda dipakai untuk memperbaiki pelaksanaan PBL.');
  try { form.setRequireLogin(true); } catch (e) { /* hanya tersedia di akun Workspace */ }

  // Bagian 1: persetujuan dan kelompok
  form.addCheckboxItem().setTitle('Persetujuan / Consent').setRequired(true)
    .setChoiceValues(['Saya telah membaca pernyataan privasi dan bersedia mengisi survei ini. / I have read the privacy statement and agree to take part.']);
  const qKelompok = form.addMultipleChoiceItem().setTitle('Program studi dan semester / Study program and semester').setRequired(true);

  // Bagian per program studi dan semester
  const halaman = KELOMPOK.map(function (k) {
    const hal = form.addPageBreakItem().setTitle(k.label)
      .setHelpText('Jawab untuk mata kuliah PBL di semester Anda.');
    form.addListItem().setTitle('Kelas / Class').setRequired(true)
      .setChoiceValues(k.huruf.split('').map(function (h) { return k.kode + h; }));
    form.addGridItem().setTitle('Tugas mata kuliah merupakan bagian dari proyek, bukan tugas tambahan. / Course assignments are part of the project, not extra work.')
      .setRows(k.mk).setColumns(YA_TIDAK).setRequired(true);
    form.addGridItem().setTitle('Materi diberikan sebelum kami membutuhkannya untuk milestone. / Material is given before we need it for a milestone.')
      .setRows(k.mk).setColumns(YA_TIDAK).setRequired(true);
    form.addGridItem().setTitle('Bentuk tugas utama pada mata kuliah ini / Main type of assignment in this course')
      .setRows(k.mk).setColumns(['Hasil kerja proyek PBL', 'Latihan dengan konteks proyek', 'Latihan umum', 'Kuis atau ujian', 'Tidak tahu']).setRequired(true);
    form.addGridItem().setTitle('Porsi nilai dari proyek PBL yang disampaikan dosen / Share of the grade from the PBL project, as stated by the lecturer')
      .setRows(k.mk).setColumns(['1-25%', '26-50%', '> 50%', 'Tidak disampaikan']).setRequired(true);
    return hal;
  });

  // Bagian umum
  const umum = form.addPageBreakItem().setTitle('Pengalaman dan Pelaksanaan PBL');
  form.addMultipleChoiceItem().setRequired(true)
    .setTitle('Berapa semester saya pernah mengikuti PBL sebelum semester ini? / How many semesters have I taken part in PBL before this semester?')
    .setChoiceValues(['Belum pernah / Never', '1 semester', '2 semester', '3 semester atau lebih / 3 or more']);
  form.addGridItem().setTitle('Pelaksanaan PBL / PBL operations').setRows(PELAKSANAAN).setColumns(SETUJU).setRequired(true);
  form.addGridItem().setTitle('Dosen-dosen di kelas saya... / The lecturers in my class...')
    .setRows(['Dosen mata kuliah berbeda mengetahui progres proyek kami. / Lecturers of different courses know about our project progress.',
      'Arahan dosen antar mata kuliah konsisten satu sama lain. / Guidance from lecturers of different courses is consistent.',
      'Tim kami tahu harus menghubungi dosen siapa ketika ada kendala proyek. / Our team knows which lecturer to contact about project problems.'])
    .setColumns(YA_TIDAK).setRequired(true);
  form.addGridItem().setTitle('Sejak awal semester... / Since the start of the semester...')
    .setRows(['Tenggat tugas antar mata kuliah bertabrakan. / Assignment deadlines across courses clash.',
      'Kendala tim kami baru diketahui dosen saat review milestone. / Lecturers only find out about our problems at milestone reviews.'])
    .setColumns(SERING).setRequired(true);
  form.addMultipleChoiceItem().setRequired(true)
    .setTitle('Sejak awal semester, berapa kali tim saya berkonsultasi dengan dosen di luar jam kuliah? / Since the start of the semester, how many times has my team consulted a lecturer outside class?')
    .setChoiceValues(['0 kali / times', '1-2 kali / times', '3-5 kali / times', 'Lebih dari 5 kali / More than 5 times']);
  form.addMultipleChoiceItem().setRequired(true)
    .setTitle('Bagaimana beban kerja PBL dibandingkan dengan waktu yang tersedia? / How is the PBL workload compared with the time available?')
    .setChoiceValues(['1 Sangat ringan / Very light', '2 Ringan / Light', '3 Sesuai / Appropriate', '4 Berat / Heavy', '5 Sangat berat / Very heavy']);
  form.addCheckboxItem().setTitle('Kendala terkait materi dan tugas (maks. 2) / Problems with material and assignments (up to 2)')
    .setChoiceValues(KENDALA_MATERI).showOtherOption(true).setRequired(true).setValidation(maksimal_(2));

  form.addPageBreakItem().setTitle('Manfaat, Hal Baik, dan Perbaikan');
  form.addGridItem().setTitle('Manfaat PBL / Benefits of PBL').setRows(MANFAAT).setColumns(SETUJU).setRequired(true);
  form.addCheckboxItem().setTitle('Hal apa yang paling baik dari pelaksanaan PBL sejauh ini? (maks. 3) / What has been best about PBL so far? (up to 3)')
    .setChoiceValues(BAIK).showOtherOption(true).setRequired(true).setValidation(maksimal_(3));
  form.addCheckboxItem().setTitle('Hal apa yang paling perlu diperbaiki? (maks. 3) / What most needs improvement? (up to 3)')
    .setChoiceValues(MASALAH).showOtherOption(true).setRequired(true).setValidation(maksimal_(3));
  form.addParagraphTextItem()
    .setTitle('Saran perbaikan atau hal baik yang sebaiknya dipertahankan (opsional) / Suggestions for improvement or good things to keep (optional)')
    .setHelpText('Jangan menulis nama orang. Do not write anyone\'s name. Contoh / Example: Jadwal konsultasi dengan dosen sebaiknya tetap tiap minggu. / Weekly consultation slots with lecturers should be kept.');

  // Navigasi: pilihan kelompok membuka bagiannya, lalu semua lanjut ke bagian umum.
  qKelompok.setChoices(KELOMPOK.map(function (k, i) { return qKelompok.createChoice(k.label, halaman[i]); }));
  // setGoToPage pada pemisah halaman berlaku untuk halaman SEBELUM pemisah itu.
  for (let i = 1; i < halaman.length; i++) halaman[i].setGoToPage(umum);

  Logger.log('Form peserta : ' + form.getPublishedUrl());
  Logger.log('Form edit    : ' + form.getEditUrl());
}
