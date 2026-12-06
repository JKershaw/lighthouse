<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<HTML>
 <HEAD>
   <TITLE> Automated usage of Gitlab
   </TITLE>
   <LINK REL="Index" HREF="index.html" >
   <LINK REL="made" HREF="mailto:[email withheld by Lighthouse]?Subject=Re%3A%20Automated%20usage%20of%20Gitlab&In-Reply-To=[email withheld by Lighthouse]%3E">
   <META NAME="robots" CONTENT="index,nofollow">
   <style type="text/css">
       pre {
           white-space: pre-wrap;       /* css-2.1, curent FF, Opera, Safari */
           }
   </style>
   <META http-equiv="Content-Type" content="text/html; charset=utf-8">
   
   <LINK REL="Next"  HREF="001155.html">
 </HEAD>
 <BODY BGCOLOR="#ffffff">
   <H1>Automated usage of Gitlab</H1>
    <B>Ben Cooksley</B> 
    <A HREF="mailto:[email withheld by Lighthouse]?Subject=Re%3A%20Automated%20usage%20of%20Gitlab&In-Reply-To=[email withheld by Lighthouse]%3E"
       TITLE="Automated usage of Gitlab">[email withheld by Lighthouse]
       </A><BR>
    <I>Sun Jul  3 11:45:37 BST 2022</I>
    <P><UL>
        
        <LI>Next message (by thread): <A HREF="001155.html">Automated usage of Gitlab
</A></li>
         <LI> <B>Messages sorted by:</B> 
              <a href="date.html#1154">[ date ]</a>
              <a href="thread.html#1154">[ thread ]</a>
              <a href="subject.html#1154">[ subject ]</a>
              <a href="author.html#1154">[ author ]</a>
         </LI>
       </UL>
    <HR>  
<!--beginarticle-->
<PRE>Hi all,

Recent analysis of the logs of our Giltab instance has revealed numerous
instances of files being directly retrieved from Gitlab (using the /raw/
API). Much to my incredible sadness, this has included accesses being made
by KDE Applications themselves.

As a reminder, automated access to the &quot;raw files&quot; API of Gitlab is
strictly prohibited and not permitted under any circumstances. The only use
of it which is allowed is within .gitlab-ci.yml files to import job
definitions from sysadmin/ci-utilities.

At this time I am tracking:
- Retrieval of qt/qt/qtbase - .qmake.conf and extra-cmake-modules -
FindUDev.cmake and COPYING-CMAKE-SCRIPTS from systems operating in
Microsoft Azure using curl.

- Retrieval of *.colors files from the Breeze repositories, originating
from KDE CI/CD servers, likely as a consequence of unit tests or Craft
builds

- Retrieval of various code examples from various repositories, originating
from KDE CI/CD servers, likely due to unit tests or Craft builds utilising
them

- Retrieval by Digikam itself of files from the Digikam code repository
(see
<A HREF="https://invent.kde.org/graphics/digikam/-/blob/master/core/libs/onlineversion/onlineversionchecker.cpp">https://invent.kde.org/graphics/digikam/-/blob/master/core/libs/onlineversion/onlineversionchecker.cpp</A>
)

The last one is particularly upsetting, as this is how we ended up with a
bad situation with Discover.

Developers - please discuss with Sysadmin before implementing functionality
in your software that communicates with KDE.org infrastructure so we can
ensure that the endpoints you are contacting are highly scalable.
Gitlab does not meet this criteria by any definition at all.

If we could please get these corrected that would be appreciated.

Thanks,
Ben
-------------- next part --------------
An HTML attachment was scrubbed...
URL: &lt;<A HREF="http://mail.kde.org/pipermail/kde-devel/attachments/20220703/973af806/attachment.htm">http://mail.kde.org/pipermail/kde-devel/attachments/20220703/973af806/attachment.htm</A>&gt;
</PRE>


<!--endarticle-->
    <HR>
    <P><UL>
        <!--threads-->
	
	<LI>Next message (by thread): <A HREF="001155.html">Automated usage of Gitlab
</A></li>
         <LI> <B>Messages sorted by:</B> 
              <a href="date.html#1154">[ date ]</a>
              <a href="thread.html#1154">[ thread ]</a>
              <a href="subject.html#1154">[ subject ]</a>
              <a href="author.html#1154">[ author ]</a>
         </LI>
       </UL>

<hr>
<a href="https://mail.kde.org/mailman/listinfo/kde-devel">More information about the kde-devel
mailing list</a><br>
</body></html>
