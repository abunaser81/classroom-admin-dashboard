const steps = [
  ['01', 'Open the dashboard', 'Go to the separate admin dashboard from the button above.'],
  ['02', 'Choose a module', 'Pick students, teachers, classes, attendance or assignments from the sidebar.'],
  ['03', 'Add, search or delete', 'Use the forms and search box — changes are saved straight to the database.']
];

export default function HomeSteps() {
  return (
    <section id="how" className="home-section">
      <p className="eyebrow">How it works</p>
      <h2>From home page to records in three steps.</h2>
      <div className="step-grid">
        {steps.map(([number, title, text]) => (
          <article className="step-card" key={number}><span>{number}</span><h3>{title}</h3><p>{text}</p></article>
        ))}
      </div>
    </section>
  );
}
