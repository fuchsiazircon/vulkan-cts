
set(DEUTIL_SRCS
	deClock.c
	deClock.h
	deCommandLine.c
	deCommandLine.h
	deDynamicLibrary.c
	deDynamicLibrary.h
	deFile.c
	deFile.h
	deProcess.h
	deSocket.c
	deSocket.h
	deTimer.c
	deTimer.h
	deTimerTest.c
	deTimerTest.h
	)

set(DEUTIL_LIBS debase dethread depool)

if (DE_OS_IS_FUCHSIA)
<<<<<<< HEAD   (d83ed3 Increase chunk size to 2000 tests)
	if (DEFINED FUCHSIA_LIBFDIO)
		set(DEUTIL_SRCS ${DEUTIL_SRCS} deFuchsiaProcess.cc)
		include_directories("${FUCHSIA_ROOT}/sdk/lib/fdio/include")
		set(DEUTIL_LIBS ${DEUTIL_LIBS} ${FUCHSIA_LIBFDIO} zircon)
	else()
		find_library(LIBFDIO_LIBRARY libfdio.so REQUIRED)
		set(DEUTIL_LIBS ${LIBFDIO_LIBRARY})
	endif()
=======
 # Process launching isn't currently supported on Fuchsia in this library.
 # Building executor and execserver will fail.
>>>>>>> BRANCH (201e6f Fix float_controls2 tests assuming RTE rounding)
else ()
	set(DEUTIL_SRCS ${DEUTIL_SRCS} deProcess.c)
endif ()

include_directories(
	../debase
	../dethread
	../depool
	)

if (DE_OS_IS_UNIX)
	set(DEUTIL_LIBS ${DEUTIL_LIBS} rt dl)
endif ()

if (DE_OS_IS_ANDROID)
	# inline keyword in headers...
	set_source_files_properties(deSocket.c COMPILE_FLAGS -std=c99)
endif ()

if (DE_OS_IS_WIN32)
	set(DEUTIL_LIBS ${DEUTIL_LIBS} ws2_32)
endif ()

if (DE_OS_IS_UNIX OR DE_OS_IS_QNX)
	add_definitions(-D_XOPEN_SOURCE=600)
endif ()

add_library(deutil STATIC ${DEUTIL_SRCS})
target_link_libraries(deutil ${DEUTIL_LIBS})
