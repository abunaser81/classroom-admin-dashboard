import DataTable from '../DataTable';

export default function DashboardRecords({ config, section, form, setForm, submit, search, setSearch, rows, remove }) {
  return (
    <>
      <section className="card form-card">
        <h2>Add record</h2>
        <form onSubmit={submit} className="form">
          {config[section].fields.map(([name, label]) => (
            <label key={name}>
              {label}
              <input required value={form[name] || ''} onChange={(event) => setForm({ ...form, [name]: event.target.value })} placeholder={label} />
            </label>
          ))}
          <button className="primary" type="submit">Add record</button>
        </form>
      </section>
      <div className="search">
        <input value={search} onChange={(event) => setSearch(event.target.value)} placeholder={'Search ' + config[section].title.toLowerCase() + '…'} />
      </div>
      <DataTable title={config[section].title} columns={config[section].columns} rows={rows} onDelete={remove} />
    </>
  );
}
