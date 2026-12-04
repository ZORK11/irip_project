import Image from "next/image";
import styles from "./mainPage.module.css";
import Calendar from "@/components/calendars";
import { getEventsEventsGet } from "@/api/generated";

import { Suspense } from "react";
import { connection } from "next/server";

async function EventsSection() {
  await connection();
  const year = new Date().getFullYear();
  const response = await getEventsEventsGet({
    from: `${year}-01-01 00:00:00`,
    to: `${year + 1}-01-01 00:00:00`,
  });

  if (response.status !== 200) {
    throw new Error(`Не удалось загрузить события: ${response.status}`);
  }
  console.log(response.status);
  return <Calendar events={response.data} />;
}

export default function Home() {
  return (
    <div className="h-full">
      <main className={styles.mainPageContainer}>
        <div className={styles.mainPageHeader}>
          <Image
            className={styles.mainPageHeaderLogo}
            src="/shrek.png"
            alt="Logo"
            width={80}
            height={80}
            priority
          />
          <div className={styles.mainPageHeaderTitle}>
            Календарь активностей
          </div>
        </div>
        <Suspense fallback={<div>Загрузка событий...</div>}>
          <EventsSection />
        </Suspense>
        <div className={styles.mainPageNavigation}>
          <Image
            className={styles.mainPageNavigationLogo}
            src="/information.png"
            alt="Logo"
            width={80}
            height={80}
            priority
          />
          <Image
            className={styles.mainPageNavigationLogo}
            src="/calendar.png"
            alt="Logo"
            width={80}
            height={80}
            priority
          />
          <Image
            className={styles.mainPageNavigationLogo}
            src="/settings.png"
            alt="Logo"
            width={80}
            height={80}
            priority
          />
        </div>
      </main>
    </div>
  );
}
