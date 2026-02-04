import Link from "next/link";

export default function NavAdmin(){
    return (
      <nav className="flex gap-6 p-4 bg-gray-900 text-white">
        <Link href="/admin">Home</Link>
      </nav>
    )
}