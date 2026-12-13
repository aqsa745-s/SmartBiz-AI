import type { Metadata } from 'next';
import './globals.css';
export const metadata: Metadata = {
  title: 'SmartBiz AI | Business Management Suite',
  description: 'A unified business workspace for sales, inventory, customers, finance and AI-powered insights.'
};
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
