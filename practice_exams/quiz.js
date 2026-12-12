// PPDS practice exams, EXAM MODE: no answers until the student presses "Show score and answers".
// Questions:  ::: {.question data-type="tf|ma" data-answer="B,D"}  (tf = one answer, ma = select all correct)
// ::: {#exam data-sample="25"}  keeps a random sample of the questions inside it (mixed page).
// ::: {#score} is the sticky progress/score bar; ::: {#finish} gets the second finish button.
// Scoring: True/False 1 point if right. Select all: each option marked right (ticked if correct, not ticked
// if wrong) gives 1/(number of options) point. "Fully right" counts questions with every option right.
document.addEventListener("DOMContentLoaded", () => {
  const exam = document.getElementById("exam");
  if (exam && exam.dataset.sample) {
    const all = [...exam.querySelectorAll(":scope > div.question")];
    const keep = new Set();
    const n = Math.min(Number(exam.dataset.sample), all.length);
    while (keep.size < n) keep.add(all[Math.floor(Math.random() * all.length)]);
    all.forEach(q => { if (!keep.has(q)) q.remove(); });
  }

  const questions = [...document.querySelectorAll("div.question")];
  const scoreBox = document.getElementById("score");
  const finishBox = document.getElementById("finish");
  const buttons = [];
  let finished = false;

  questions.forEach((q, n) => {
    const kind = q.dataset.type;
    const list = q.querySelector(":scope > ul");
    const hint = document.createElement("p");
    hint.className = "kind";
    hint.textContent = kind === "tf" ? "Select ONE answer." : "Select ALL correct answers.";
    list.before(hint);
    list.classList.add("options");
    list.querySelectorAll(":scope > li").forEach((li, i) => {
      const letter = String.fromCharCode(65 + i);
      const input = document.createElement("input");
      input.type = kind === "tf" ? "radio" : "checkbox";
      input.name = "q" + n;
      input.value = letter;
      input.addEventListener("change", () => { q.classList.add("answered"); progress(); });
      const label = document.createElement("label");
      label.append(input, ` ${letter}) `);
      while (li.firstChild) label.append(li.firstChild);
      li.append(label);
    });
    const feedback = document.createElement("p");
    feedback.className = "feedback";
    list.after(feedback);
  });

  const makeButton = (where) => {
    const b = document.createElement("button");
    b.className = "btn btn-primary btn-sm finish-button";
    b.addEventListener("click", finish);
    where.append(b);
    buttons.push(b);
  };
  const status = document.createElement("span");
  if (scoreBox) { scoreBox.append(status); makeButton(scoreBox); }
  if (finishBox) makeButton(finishBox);

  function answeredCount() {
    return questions.filter(q => q.querySelector("input:checked")).length;
  }

  function progress() {
    if (finished) return;
    const done = answeredCount();
    const all = done === questions.length;
    status.textContent = `Answered: ${done} / ${questions.length}`;
    buttons.forEach(b => {
      b.textContent = all ? "All answered: show score and answers" : "Show score and answers";
      b.classList.toggle("btn-success", all);
      b.classList.toggle("btn-primary", !all);
    });
  }

  function finish() {
    const missing = questions.length - answeredCount();
    if (missing > 0 && !window.confirm(
        `${missing} question(s) are not answered yet. Show the score and the answers anyway?`)) return;
    finished = true;
    let points = 0, fullyRight = 0;
    questions.forEach(q => {
      const answer = q.dataset.answer.split(",").map(s => s.trim());
      const inputs = [...q.querySelectorAll("input")];
      let rightOptions = 0;
      inputs.forEach(i => {
        const correct = answer.includes(i.value);
        if (i.checked === correct) rightOptions += 1;
        if (correct) i.closest("li").classList.add("correct-option");
        if (i.checked && !correct) i.closest("li").classList.add("wrong-choice");
        i.disabled = true;
      });
      const allRight = rightOptions === inputs.length;
      const p = q.dataset.type === "tf" ? (allRight ? 1 : 0) : rightOptions / inputs.length;
      points += p;
      if (allRight) fullyRight += 1;
      const fb = q.querySelector(".feedback");
      const unanswered = !q.querySelector("input:checked");
      if (allRight) { fb.textContent = "Correct (1 point)."; fb.classList.add("right"); }
      else if (q.dataset.type === "ma" && !unanswered && p > 0) {
        fb.textContent = `Partly right: ${rightOptions} of ${inputs.length} options right (${p.toFixed(2)} points). The answer is ${answer.join(", ")}.`;
        fb.classList.add("partly");
      } else {
        fb.textContent = (unanswered ? "Not answered" : "Wrong") + ` (${p.toFixed(2)} points). The answer is ${answer.join(", ")}.`;
        fb.classList.add("wrong");
      }
      const explanation = q.querySelector(":scope > .explanation");
      if (explanation) explanation.style.display = "block";
    });
    const summary = `Score: ${Number(points.toFixed(2))} / ${questions.length} · ${fullyRight} of ${questions.length} questions fully right`;
    status.textContent = summary;
    buttons.forEach(b => {
      b.textContent = "Start again";
      b.className = "btn btn-outline-secondary btn-sm finish-button";
      b.removeEventListener("click", finish);
      b.addEventListener("click", () => window.location.reload());
    });
    if (finishBox) {
      const result = document.createElement("p");
      result.className = "final-score";
      result.textContent = summary;
      finishBox.prepend(result);
    }
    window.scrollTo(0, 0);
  }

  progress();
});
