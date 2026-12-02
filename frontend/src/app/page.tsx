import Image from "next/image";
import styles from "./mainPage.module.css";
import Calendar from "./components/calendars";

export default function Home() {
  return (
    <div className="h-full">
      <main className={styles.mainPageContainer}>
        {/* <Image
          className=""
          src="/shrek.png"
          alt="Next.js logo"
          width={100}
          height={100}
          priority
        />
        <Image
          className=""
          src="/shrek.png"
          alt="Next.js logo"
          width={100}
          height={100}
          priority
        /> */}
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
        <div className={styles.mainPageCalendar}>
          <Calendar />
        </div>
        <div className={styles.mainPageToday}>
          <strong className={styles.mainPageTodayTitle}>Сегодня</strong>
          <div className={styles.mainPageTodayItem}>
            <div className={styles.mainPageTodayItemTextContainer}>
              <strong className={styles.mainPageTodayItemTitle}>
                Открытие ШВЗиС
              </strong>
              <p className={styles.mainPageTodayItemTime}>18:00</p>
              <p className={styles.mainPageTodayItemDesc}>
                Описание события, которое будет происходить сегод...
              </p>
            </div>
            <div className={styles.mainPageTodayItemButtonsContainer}>
              <button className={styles.mainPageTodayItemButton}>
                Подробнее
              </button>
              <button className={styles.mainPageTodayItemButton}>
                Участвовать
              </button>
            </div>
          </div>
          <div className={styles.mainPageTodayItem}>
            <div className={styles.mainPageTodayItemTextContainer}>
              <strong className={styles.mainPageTodayItemTitle}>
                Открытие ШВЗиС
              </strong>
              <p className={styles.mainPageTodayItemTime}>18:00</p>
              <p className={styles.mainPageTodayItemDesc}>
                Описание события, которое будет происходить сегод...
              </p>
            </div>
            <div className={styles.mainPageTodayItemButtonsContainer}>
              <button className={styles.mainPageTodayItemButton}>
                Подробнее
              </button>
              <button className={styles.mainPageTodayItemButton}>
                Участвовать
              </button>
            </div>
          </div>
        </div>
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
