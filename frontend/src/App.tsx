import { ArrowRight, Bot, CheckSquare, MessageCircle, Network } from 'lucide-react'
import { Link, Route, Routes } from 'react-router-dom'

const highlights = [
  {
    icon: Network,
    title: 'Visual brainstorming',
    description: 'Bring ideas together on a shared canvas and make the connections visible.',
  },
  {
    icon: CheckSquare,
    title: 'Work that moves forward',
    description: 'Turn decisions into clear next steps and keep projects moving.',
  },
  {
    icon: MessageCircle,
    title: 'Context in one place',
    description: 'Keep discussions, decisions, and project knowledge connected.',
  },
  {
    icon: Bot,
    title: 'Human + AI collaboration',
    description: 'Make room for AI teammates alongside the people doing the work.',
  },
]

function HomePage() {
  return (
    <main className="min-h-screen overflow-hidden bg-slate-50 text-slate-900">
      <header className="mx-auto flex w-full max-w-7xl items-center justify-between px-6 py-6 lg:px-10">
        <Link aria-label="ezy-connect home" className="flex items-center gap-3" to="/">
          <span className="grid h-10 w-10 place-items-center rounded-xl bg-indigo-600 text-lg font-bold text-white">
            e
          </span>
          <span className="text-lg font-semibold tracking-tight">ezy-connect</span>
        </Link>
        <span className="rounded-full border border-slate-200 bg-white px-4 py-2 text-sm font-medium text-slate-600">
          Early foundation
        </span>
      </header>

      <section className="mx-auto grid w-full max-w-7xl items-center gap-14 px-6 pb-20 pt-16 lg:grid-cols-[1.1fr_0.9fr] lg:px-10 lg:pb-28 lg:pt-24">
        <div>
          <p className="mb-6 inline-flex items-center gap-2 rounded-full bg-indigo-50 px-3.5 py-2 text-sm font-medium text-indigo-700">
            <span className="h-2 w-2 rounded-full bg-indigo-500" />
            A better way to build together
          </p>
          <h1 className="max-w-3xl text-5xl font-semibold leading-[1.08] tracking-tight sm:text-6xl lg:text-7xl">
            Big ideas deserve
            <span className="block text-indigo-600">better teamwork.</span>
          </h1>
          <p className="mt-7 max-w-xl text-lg leading-8 text-slate-600">
            Connect Ideas. Collaborate Intelligently. Execute Faster. Bring people, projects,
            and AI teammates into one shared workspace.
          </p>
          <Link
            className="mt-9 inline-flex items-center gap-2 rounded-xl bg-indigo-600 px-5 py-3.5 font-semibold text-white shadow-lg shadow-indigo-200 transition hover:bg-indigo-700"
            to="/workspace"
          >
            Explore the workspace
            <ArrowRight aria-hidden="true" size={18} />
          </Link>
        </div>

        <div className="relative mx-auto w-full max-w-lg">
          <div className="absolute -inset-8 rounded-[3rem] bg-gradient-to-br from-indigo-100 via-sky-50 to-violet-100 blur-2xl" />
          <div className="relative rounded-3xl border border-slate-200/80 bg-white p-5 shadow-2xl shadow-slate-200/70 sm:p-7">
            <div className="flex items-center justify-between border-b border-slate-100 pb-5">
              <div>
                <p className="text-sm font-semibold">Product launch</p>
                <p className="mt-1 text-xs text-slate-500">Shared team space</p>
              </div>
              <div className="flex -space-x-2">
                <span className="grid h-8 w-8 place-items-center rounded-full border-2 border-white bg-amber-100 text-xs font-semibold text-amber-800">J</span>
                <span className="grid h-8 w-8 place-items-center rounded-full border-2 border-white bg-emerald-100 text-xs font-semibold text-emerald-800">M</span>
                <span className="grid h-8 w-8 place-items-center rounded-full border-2 border-white bg-indigo-100 text-xs font-semibold text-indigo-800">AI</span>
              </div>
            </div>
            <div className="my-6 rounded-2xl bg-slate-50 p-5">
              <div className="mb-4 flex items-center justify-between">
                <p className="text-xs font-semibold uppercase tracking-wider text-slate-500">Project pulse</p>
                <span className="rounded-full bg-emerald-100 px-2.5 py-1 text-xs font-medium text-emerald-700">On track</span>
              </div>
              <div className="grid grid-cols-3 gap-3">
                <div className="rounded-xl bg-white p-3">
                  <p className="text-2xl font-semibold">12</p>
                  <p className="mt-1 text-xs text-slate-500">Open tasks</p>
                </div>
                <div className="rounded-xl bg-white p-3">
                  <p className="text-2xl font-semibold">4</p>
                  <p className="mt-1 text-xs text-slate-500">Decisions</p>
                </div>
                <div className="rounded-xl bg-white p-3">
                  <p className="text-2xl font-semibold">3</p>
                  <p className="mt-1 text-xs text-slate-500">Teammates</p>
                </div>
              </div>
            </div>
            <div className="space-y-3">
              <div className="flex items-center gap-3 rounded-xl border border-slate-100 p-3.5">
                <span className="grid h-9 w-9 place-items-center rounded-lg bg-violet-50 text-violet-600"><Network size={17} /></span>
                <div className="min-w-0 flex-1">
                  <p className="truncate text-sm font-medium">Map the launch experience</p>
                  <p className="mt-1 text-xs text-slate-500">Canvas · updated just now</p>
                </div>
                <span className="h-2 w-2 rounded-full bg-indigo-500" />
              </div>
              <div className="flex items-center gap-3 rounded-xl border border-slate-100 p-3.5">
                <span className="grid h-9 w-9 place-items-center rounded-lg bg-emerald-50 text-emerald-600"><CheckSquare size={17} /></span>
                <div className="min-w-0 flex-1">
                  <p className="truncate text-sm font-medium">Review onboarding flow</p>
                  <p className="mt-1 text-xs text-slate-500">Task · assigned to Maya</p>
                </div>
                <span className="rounded-full bg-amber-50 px-2 py-1 text-xs font-medium text-amber-700">In progress</span>
              </div>
              <div className="flex items-center gap-3 rounded-xl bg-indigo-50/70 p-3.5">
                <span className="grid h-9 w-9 place-items-center rounded-lg bg-white text-indigo-600"><Bot size={17} /></span>
                <div>
                  <p className="text-sm font-medium">AI teammate is ready when you are</p>
                  <p className="mt-1 text-xs text-slate-500">A foundation for future workflows</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="border-t border-slate-200 bg-white">
        <div className="mx-auto w-full max-w-7xl px-6 py-16 lg:px-10 lg:py-20">
          <p className="text-sm font-semibold uppercase tracking-widest text-indigo-600">One connected workspace</p>
          <h2 className="mt-3 max-w-2xl text-3xl font-semibold tracking-tight sm:text-4xl">From first thought to finished work.</h2>
          <div className="mt-10 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {highlights.map(({ icon: Icon, title, description }) => (
              <article className="rounded-2xl border border-slate-200 p-5" key={title}>
                <span className="grid h-10 w-10 place-items-center rounded-xl bg-indigo-50 text-indigo-600">
                  <Icon aria-hidden="true" size={20} />
                </span>
                <h3 className="mt-5 font-semibold">{title}</h3>
                <p className="mt-2 text-sm leading-6 text-slate-600">{description}</p>
              </article>
            ))}
          </div>
        </div>
      </section>
      <footer className="border-t border-slate-200 bg-slate-50 px-6 py-6 text-center text-sm text-slate-500">
        ezy-connect · Connect Ideas. Collaborate Intelligently. Execute Faster.
      </footer>
    </main>
  )
}

function WorkspacePlaceholder() {
  return (
    <main className="grid min-h-screen place-items-center bg-slate-50 px-6 text-center">
      <div>
        <p className="text-sm font-semibold uppercase tracking-widest text-indigo-600">Coming together</p>
        <h1 className="mt-3 text-3xl font-semibold tracking-tight">Your workspace foundation is ready.</h1>
        <p className="mx-auto mt-3 max-w-lg text-slate-600">
          This first milestone establishes the application structure. Collaboration features
          will be built in a later milestone.
        </p>
        <Link className="mt-6 inline-block font-semibold text-indigo-600 hover:text-indigo-700" to="/">
          Back to home
        </Link>
      </div>
    </main>
  )
}

export default function App() {
  return (
    <Routes>
      <Route element={<HomePage />} path="/" />
      <Route element={<WorkspacePlaceholder />} path="/workspace" />
    </Routes>
  )
}
