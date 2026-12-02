import Link from "next/link";

export const instant = false;

// Временные данные для теста маршрутизации
const MOCK_LESSONS = [
  {
    id: 1,
    time: "09:00 – 10:30",
    subject: "Высшая математика",
    room: "Ауд. 304",
    teacher: "Иванов И.И.",
  },
  {
    id: 2,
    time: "10:45 – 12:15",
    subject: "Программирование на Python",
    room: "Ауд. 512",
    teacher: "Петров П.П.",
  },
  {
    id: 3,
    time: "13:00 – 14:30",
    subject: "Базы данных (PostgreSQL)",
    room: "Ауд. 201",
    teacher: "Сидорова А.В.",
  },
];

export default async function GroupSchedulePage({
  params,
  searchParams,
}: PageProps<"/group/[groupId]">) {
  // 1. Достаем название группы из URL (например, из /group/ivt-101)
  const { groupId } = await params;
  // Декодируем кириллицу на случай, если в URL передали /group/ИВТ-101
  const decodedGroup = decodeURIComponent(groupId);

  // 2. Достаем номер недели из параметров после знака ? (например, ?week=2)
  const { week } = await searchParams;
  const currentWeek = week === "2" ? "2" : "1";

  return (
    <main className="min-h-screen bg-slate-50 p-6 text-slate-900">
      <div className="mx-auto max-w-3xl">
        {/* Кнопка возврата на главную */}
        <Link
          href="/"
          className="inline-flex items-center text-sm font-medium text-blue-600 hover:underline"
        >
          ← Назад к выбору группы
        </Link>

        {/* Заголовок с параметром из маршрута */}
        <div className="mt-4 flex flex-wrap items-center justify-between gap-4">
          <div>
            <h1 className="text-3xl font-bold">Группа {decodedGroup}</h1>
            <p className="text-slate-500">
              Понедельник • Неделя №{currentWeek}
            </p>
          </div>

          {/* Переключение недель через query-параметры (searchParams) */}
          <div className="flex gap-2 rounded-xl bg-slate-200/70 p-1">
            <Link
              href={`/group/${groupId}?week=1`}
              className={`rounded-lg px-4 py-1.5 text-sm font-medium transition ${
                currentWeek === "1"
                  ? "bg-white text-slate-900 shadow-sm"
                  : "text-slate-600 hover:text-slate-900"
              }`}
            >
              1 неделя (Числитель)
            </Link>
            <Link
              href={`/group/${groupId}?week=2`}
              className={`rounded-lg px-4 py-1.5 text-sm font-medium transition ${
                currentWeek === "2"
                  ? "bg-white text-slate-900 shadow-sm"
                  : "text-slate-600 hover:text-slate-900"
              }`}
            >
              2 неделя (Знаменатель)
            </Link>
          </div>
        </div>

        {/* Карточки пар */}
        <div className="mt-8 space-y-3">
          {MOCK_LESSONS.map((lesson) => (
            <div
              key={lesson.id}
              className="flex flex-col justify-between rounded-xl border border-slate-200 bg-white p-4 shadow-sm sm:flex-row sm:items-center"
            >
              <div>
                <span className="text-xs font-semibold uppercase tracking-wider text-blue-600">
                  {lesson.time}
                </span>
                <h2 className="mt-1 text-lg font-semibold">{lesson.subject}</h2>
                <p className="text-sm text-slate-500">{lesson.teacher}</p>
              </div>
              <div className="mt-3 sm:mt-0">
                <span className="inline-block rounded-lg bg-slate-100 px-3 py-1 text-sm font-medium text-slate-700">
                  {lesson.room}
                </span>
              </div>
            </div>
          ))}
        </div>

        {/* Быстрый тест перехода на другие динамические маршруты */}
        <div className="mt-10 border-t border-slate-200 pt-6">
          <p className="text-sm text-slate-500">
            Протестируй переход на другие группы:
          </p>
          <div className="mt-2 flex gap-3">
            <Link
              href="/group/ИВТ-101"
              className="text-sm text-blue-600 hover:underline"
            >
              /group/ИВТ-101
            </Link>
            <Link
              href="/group/ПИ-202"
              className="text-sm text-blue-600 hover:underline"
            >
              /group/ПИ-202
            </Link>
            <Link
              href="/group/тест-любого-слова"
              className="text-sm text-blue-600 hover:underline"
            >
              /group/тест-любого-слова
            </Link>
          </div>
        </div>
      </div>
    </main>
  );
}
