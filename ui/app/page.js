import Link from 'next/link'
export default function Home(){
  const pages=['dashboard','runs','strategies','candidates','portfolios','orders','pnl','alerts','admin']
  return <main><h1>Market Neutral Control UI</h1>{pages.map(p=><div key={p}><Link href={`/${p}`}>{p}</Link></div>)}</main>
}
