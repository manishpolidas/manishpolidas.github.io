/** Shared UI primitives. Use these everywhere so pages look like one product. */
import type { ButtonHTMLAttributes, ReactNode } from 'react';

export function cx(...c: (string | false | null | undefined)[]) {
  return c.filter(Boolean).join(' ');
}

export function Card({ children, className }: { children: ReactNode; className?: string }) {
  return <div className={cx('rounded-3xl bg-ink-850 ring-1 ring-white/5', className)}>{children}</div>;
}

export function Stat({
  label,
  value,
  unit,
  hint,
  className,
  big,
}: {
  label: string;
  value: ReactNode;
  unit?: string;
  hint?: ReactNode;
  className?: string;
  big?: boolean;
}) {
  return (
    <Card className={cx('p-4', className)}>
      <div className="text-[11px] font-medium uppercase tracking-wider text-slate-400">{label}</div>
      <div className="mt-1 flex items-baseline gap-1">
        <span className={cx('font-semibold tabular-nums text-white', big ? 'text-3xl' : 'text-2xl')}>{value}</span>
        {unit && <span className="text-sm text-slate-400">{unit}</span>}
      </div>
      {hint && <div className="mt-0.5 text-xs text-slate-500">{hint}</div>}
    </Card>
  );
}

type Variant = 'primary' | 'secondary' | 'danger' | 'ghost' | 'warn';
const variants: Record<Variant, string> = {
  primary: 'bg-accent text-ink-950 hover:brightness-110',
  secondary: 'bg-ink-700 text-white hover:bg-ink-600',
  danger: 'bg-rose-500 text-white hover:bg-rose-400',
  warn: 'bg-amber-400 text-ink-950 hover:bg-amber-300',
  ghost: 'bg-transparent text-slate-300 hover:bg-white/5',
};

export function Button({
  variant = 'secondary',
  className,
  ...p
}: ButtonHTMLAttributes<HTMLButtonElement> & { variant?: Variant }) {
  return (
    <button
      {...p}
      className={cx(
        'inline-flex items-center justify-center gap-2 rounded-2xl px-4 py-3 text-sm font-semibold transition active:scale-[0.98] disabled:opacity-40 disabled:active:scale-100',
        variants[variant],
        className,
      )}
    />
  );
}

export function PageHeader({ title, subtitle, right }: { title: string; subtitle?: ReactNode; right?: ReactNode }) {
  return (
    <div className="mb-5 flex items-end justify-between gap-3">
      <div>
        <h1 className="text-2xl font-bold tracking-tight text-white">{title}</h1>
        {subtitle && <p className="mt-1 text-sm text-slate-400">{subtitle}</p>}
      </div>
      {right}
    </div>
  );
}

export function Field({ label, children, hint }: { label: string; children: ReactNode; hint?: ReactNode }) {
  return (
    <label className="block">
      <span className="mb-1 block text-xs font-medium text-slate-400">{label}</span>
      {children}
      {hint && <span className="mt-1 block text-xs text-slate-500">{hint}</span>}
    </label>
  );
}

export const inputCls =
  'w-full rounded-xl bg-ink-900 px-3 py-2.5 text-sm text-white ring-1 ring-white/10 placeholder:text-slate-600 focus:outline-none focus:ring-2 focus:ring-accent/60';

export function Empty({ title, children }: { title: string; children?: ReactNode }) {
  return (
    <Card className="p-8 text-center">
      <div className="text-base font-semibold text-white">{title}</div>
      {children && <div className="mt-2 text-sm text-slate-400">{children}</div>}
    </Card>
  );
}
