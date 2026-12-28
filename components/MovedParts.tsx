"use client";

import { useRouter } from "next/navigation";
import { useEffect } from "react";

/** Old links to a part of this page that now lives on another one. The browser never sends the # part to the server, so it's done here. */
export default function MovedParts({ to, ids }: { to: string; ids: string[] }) {
  const router = useRouter();
  useEffect(() => {
    const id = location.hash.slice(1);
    if (ids.includes(id)) router.replace(`${to}#${id}`);
  }, [router, to, ids]);
  return null;
}
