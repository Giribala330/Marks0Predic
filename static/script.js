
const form = document.getElementById('checkForm');
const result = document.getElementById('result');
const studentMeta = document.getElementById('studentMeta');
const marksTable = document.getElementById('marksTable');
const totalEl = document.getElementById('total');
const pctEl = document.getElementById('percentage');
const gradeEl = document.getElementById('grade');
const commentEl = document.getElementById('comment');

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const formData = new FormData(form);
  const res = await fetch('/check', { method: 'POST', body: formData });
  if (!res.ok) {
    result.classList.remove('hidden');
    studentMeta.innerHTML = '';
    marksTable.innerHTML = '<tr><td>—</td><td>—</td></tr>';
    totalEl.textContent = '—';
    pctEl.textContent = '—';
    gradeEl.textContent = '—';
    commentEl.textContent = 'Student not found. Please verify the Section/ID.';
    return;
  }
  const data = await res.json();
  const s = data.student;
  studentMeta.innerHTML = `<div><strong>${s.name}</strong> • ID: ${s.id} • Section ${s.section} • ${s.second_language} • ${s.stream}</div>`;
  marksTable.innerHTML = '<tr><th>Subject</th><th>Marks (out of 100)</th></tr>';
  Object.entries(data.marks).forEach(([k,v]) => {
    const row = document.createElement('tr');
    row.innerHTML = `<td>${k}</td><td>${v}</td>`;
    marksTable.appendChild(row);
  });
  totalEl.textContent = data.total;
  pctEl.textContent = data.percentage;
  gradeEl.textContent = data.grade;
  commentEl.textContent = data.comment;
  result.classList.remove('hidden');
});
